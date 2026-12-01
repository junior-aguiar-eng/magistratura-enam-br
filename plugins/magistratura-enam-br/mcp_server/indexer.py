import hashlib
import os
import re
import stat as stat_module
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

from .config import LibraryConfig
from .paths import PathSecurityError

HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$")


@dataclass(frozen=True)
class IndexingResult:
    manifest: dict
    indexed_count: int
    reused_count: int
    removed_count: int
    ignored_files: tuple[dict, ...]


@dataclass(frozen=True)
class _MarkdownSnapshot:
    relative_path: str
    size_bytes: int
    modified_at: str
    sha256: str
    text: str


class _FileTooLargeError(ValueError):
    """Arquivo excede o limite configurado durante a leitura."""


def _identifier(prefix: str, value: str) -> str:
    digest = hashlib.sha256(value.encode("utf-8")).hexdigest()[:24]
    return f"{prefix}_{digest}"


def _relative(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def _is_excluded(relative: Path, exclusions: set[str]) -> bool:
    return any(part in exclusions or part.startswith(".") for part in relative.parts[:-1])


def _discover_markdown(config: LibraryConfig) -> tuple[list[Path], list[dict]]:
    root = config.library_root
    exclusions = set(config.excluded_directories)
    discovered: list[Path] = []
    ignored: list[dict] = []
    for current, directories, files in os.walk(root, topdown=True, followlinks=False):
        current_path = Path(current)
        relative_directory = current_path.relative_to(root)
        pruned: list[str] = []
        for directory in directories:
            relative = relative_directory / directory
            if directory in exclusions or directory.startswith("."):
                pruned.append(directory)
                for item in sorted((current_path / directory).rglob("*.md")):
                    if item.is_file():
                        ignored.append({"relative_path": _relative(item, root), "reason": "excluded_directory"})
        directories[:] = [item for item in directories if item not in pruned]

        for filename in files:
            path = current_path / filename
            if path.suffix.casefold() != ".md":
                continue
            relative = path.relative_to(root)
            if _is_excluded(relative, exclusions):
                ignored.append({"relative_path": relative.as_posix(), "reason": "excluded_directory"})
                continue
            discovered.append(relative)
    return sorted(discovered, key=lambda item: item.as_posix().casefold()), sorted(
        ignored, key=lambda item: item["relative_path"].casefold()
    )


def _validate_relative_markdown(relative: Path) -> None:
    if (
        relative.is_absolute()
        or not relative.parts
        or any(part in {"", ".", ".."} for part in relative.parts)
        or relative.suffix.casefold() != ".md"
    ):
        raise PathSecurityError("Caminho Markdown relativo inválido")


def _open_markdown_posix(root: Path, relative: Path) -> int:
    no_follow = getattr(os, "O_NOFOLLOW", None)
    directory_only = getattr(os, "O_DIRECTORY", None)
    if no_follow is None or directory_only is None:
        raise PathSecurityError("A plataforma não oferece abertura segura de caminhos")

    close_on_exec = getattr(os, "O_CLOEXEC", 0)
    directory_flags = os.O_RDONLY | directory_only | no_follow | close_on_exec
    file_flags = os.O_RDONLY | no_follow | close_on_exec
    directories = [os.open(root, directory_flags)]
    try:
        for part in relative.parts[:-1]:
            directories.append(os.open(part, directory_flags, dir_fd=directories[-1]))
        return os.open(relative.name, file_flags, dir_fd=directories[-1])
    finally:
        for descriptor in reversed(directories):
            os.close(descriptor)


def _normalize_windows_handle_path(value: str) -> Path:
    if value.startswith("\\\\?\\UNC\\"):
        return Path("\\\\" + value[8:])
    if value.startswith("\\\\?\\"):
        return Path(value[4:])
    return Path(value)


def _windows_api_path(path: Path) -> str:
    value = str(path)
    if value.startswith("\\\\?\\"):
        return value
    if value.startswith("\\\\"):
        return "\\\\?\\UNC\\" + value[2:]
    return "\\\\?\\" + value


def _open_markdown_windows(root: Path, relative: Path) -> int:
    import ctypes
    import msvcrt
    from ctypes import wintypes

    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    create_file = kernel32.CreateFileW
    create_file.argtypes = [
        wintypes.LPCWSTR,
        wintypes.DWORD,
        wintypes.DWORD,
        wintypes.LPVOID,
        wintypes.DWORD,
        wintypes.DWORD,
        wintypes.HANDLE,
    ]
    create_file.restype = wintypes.HANDLE
    get_final_path = kernel32.GetFinalPathNameByHandleW
    get_final_path.argtypes = [wintypes.HANDLE, wintypes.LPWSTR, wintypes.DWORD, wintypes.DWORD]
    get_final_path.restype = wintypes.DWORD
    close_handle = kernel32.CloseHandle
    close_handle.argtypes = [wintypes.HANDLE]
    close_handle.restype = wintypes.BOOL

    generic_read = 0x80000000
    share_read = 0x00000001
    open_existing = 3
    sequential_scan = 0x08000000
    invalid_handle = wintypes.HANDLE(-1).value
    boundary = root.absolute()
    handle = create_file(
        _windows_api_path(boundary / relative),
        generic_read,
        share_read,
        None,
        open_existing,
        sequential_scan,
        None,
    )
    if handle == invalid_handle:
        raise ctypes.WinError(ctypes.get_last_error())

    try:
        required = get_final_path(handle, None, 0, 0)
        if required == 0:
            raise ctypes.WinError(ctypes.get_last_error())
        buffer = ctypes.create_unicode_buffer(required + 1)
        copied = get_final_path(handle, buffer, len(buffer), 0)
        if copied == 0 or copied >= len(buffer):
            raise ctypes.WinError(ctypes.get_last_error())
        opened_path = _normalize_windows_handle_path(buffer.value)
        if not opened_path.is_relative_to(boundary):
            raise PathSecurityError("Caminho fora da biblioteca autorizada")

        descriptor = msvcrt.open_osfhandle(
            handle,
            os.O_RDONLY | getattr(os, "O_BINARY", 0) | getattr(os, "O_NOINHERIT", 0),
        )
        handle = None
        return descriptor
    finally:
        if handle is not None:
            close_handle(handle)


def _open_markdown(root: Path, relative: Path) -> int:
    _validate_relative_markdown(relative)
    if os.name == "nt":
        return _open_markdown_windows(root, relative)
    return _open_markdown_posix(root, relative)


def _stat_signature(metadata: os.stat_result) -> tuple[int, ...]:
    return (
        metadata.st_dev,
        metadata.st_ino,
        metadata.st_mode,
        metadata.st_size,
        metadata.st_mtime_ns,
        metadata.st_ctime_ns,
    )


def _read_markdown(config: LibraryConfig, relative: Path) -> _MarkdownSnapshot:
    descriptor = _open_markdown(config.library_root, relative)
    try:
        before = os.fstat(descriptor)
        if not stat_module.S_ISREG(before.st_mode):
            raise PathSecurityError("O alvo deve ser um arquivo regular")
        if before.st_size > config.max_file_bytes:
            raise _FileTooLargeError

        chunks: list[bytes] = []
        remaining = config.max_file_bytes + 1
        while remaining:
            chunk = os.read(descriptor, min(64 * 1024, remaining))
            if not chunk:
                break
            chunks.append(chunk)
            remaining -= len(chunk)
        content = b"".join(chunks)
        after = os.fstat(descriptor)
        if len(content) > config.max_file_bytes:
            raise _FileTooLargeError
        if _stat_signature(before) != _stat_signature(after) or len(content) != after.st_size:
            raise PathSecurityError("O arquivo mudou durante a indexação")

        text = content.decode("utf-8")
        return _MarkdownSnapshot(
            relative_path=relative.as_posix(),
            size_bytes=after.st_size,
            modified_at=datetime.fromtimestamp(after.st_mtime, UTC).isoformat().replace("+00:00", "Z"),
            sha256=hashlib.sha256(content).hexdigest(),
            text=text,
        )
    finally:
        os.close(descriptor)


def _chunks(relative_path: str, text: str) -> tuple[str, list[dict]]:
    title = Path(relative_path).stem
    current_heading: str | None = None
    body: list[str] = []
    sections: list[tuple[str | None, str]] = []

    def flush() -> None:
        content = "\n".join(body).strip()
        if content:
            sections.append((current_heading, content))
        body.clear()

    for line in text.splitlines():
        match = HEADING.match(line)
        if match:
            flush()
            current_heading = match.group(2).strip()
            if match.group(1) == "#" and current_heading and title == Path(relative_path).stem:
                title = current_heading
        else:
            body.append(line)
    flush()

    chunks = [
        {
            "chunk_id": _identifier("chk", f"{relative_path}\0{ordinal}\0{heading}\0{content}"),
            "heading": heading,
            "ordinal": ordinal,
            "text": content,
        }
        for ordinal, (heading, content) in enumerate(sections)
    ]
    return title, chunks


def _document(snapshot: _MarkdownSnapshot) -> dict:
    title, chunks = _chunks(snapshot.relative_path, snapshot.text)
    return {
        "schema_version": "1.0.0",
        "document_id": _identifier("doc", snapshot.relative_path),
        "relative_path": snapshot.relative_path,
        "size_bytes": snapshot.size_bytes,
        "modified_at": snapshot.modified_at,
        "sha256": snapshot.sha256,
        "title": title,
        "chunks": chunks,
    }


def index_library(config: LibraryConfig, previous_manifest: dict | None = None) -> IndexingResult:
    previous_documents = {
        item["relative_path"]: item for item in (previous_manifest or {}).get("documents", [])
    }
    paths, ignored = _discover_markdown(config)
    documents: list[dict] = []
    indexed_count = 0
    reused_count = 0
    for relative in paths:
        relative_path = relative.as_posix()
        try:
            snapshot = _read_markdown(config, relative)
        except _FileTooLargeError:
            ignored.append({"relative_path": relative_path, "reason": "file_too_large"})
            continue
        except (OSError, PathSecurityError):
            ignored.append({"relative_path": relative_path, "reason": "unsafe_path"})
            continue

        previous = previous_documents.get(relative_path)
        if previous is not None and previous.get("sha256") == snapshot.sha256:
            documents.append(previous)
            reused_count += 1
        else:
            documents.append(_document(snapshot))
            indexed_count += 1

    current_paths = {item["relative_path"] for item in documents}
    removed_count = len(set(previous_documents) - current_paths)
    manifest = {
        "schema_version": "1.0.0",
        "generated_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "documents": documents,
    }
    return IndexingResult(
        manifest=manifest,
        indexed_count=indexed_count,
        reused_count=reused_count,
        removed_count=removed_count,
        ignored_files=tuple(sorted(ignored, key=lambda item: item["relative_path"].casefold())),
    )
