[CmdletBinding()]
param(
    [switch]$InstalarDependencias,
    [string]$Acervo
)

$ErrorActionPreference = 'Stop'
$raiz = $PSScriptRoot
$marketplace = 'magistratura-enam-br'
$plugin = 'magistratura-enam-br'
$manifesto = Join-Path $raiz '.agents\plugins\marketplace.json'
$fontePlugin = Join-Path $raiz 'plugins\magistratura-enam-br\.codex-plugin\plugin.json'

if (-not (Test-Path -LiteralPath $manifesto)) {
    throw "Marketplace ausente: $manifesto"
}
if (-not (Test-Path -LiteralPath $fontePlugin)) {
    throw "Plugin ausente ou incompleto: $fontePlugin"
}
if (-not (Get-Command codex -ErrorAction SilentlyContinue)) {
    throw 'Codex CLI não foi encontrado. Instale ou atualize o Codex e execute novamente.'
}

if ($Acervo) {
    $pastaAcervo = Get-Item -LiteralPath $Acervo
    if ($pastaAcervo -isnot [System.IO.DirectoryInfo]) {
        throw '-Acervo deve apontar para uma pasta existente.'
    }
    $codexHome = $env:CODEX_HOME
    if (-not $codexHome) {
        $codexHome = Join-Path ([Environment]::GetFolderPath('UserProfile')) '.codex'
    }
    $codexHome = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($codexHome)
    $dadosPlugin = Join-Path $codexHome "plugins\data\$plugin-$marketplace"
    $configAcervo = Join-Path $dadosPlugin 'library-config.json'
    $configExiste = Test-Path -LiteralPath $configAcervo
    if ($configExiste) {
        $configAtual = Get-Content -LiteralPath $configAcervo -Raw -Encoding UTF8 | ConvertFrom-Json
        if ($configAtual.library_root -ne $pastaAcervo.FullName -or $configAtual.write_consent -ne $true) {
            throw "Já existe outra configuração de acervo em $configAcervo. Revise-a antes de trocar a pasta."
        }
    }
}

$configurados = (& codex plugin marketplace list 2>&1 | Out-String)
$padrao = '(?m)^Marketplace `' + [regex]::Escape($marketplace) + '`'
if ($configurados -notmatch $padrao) {
    & codex plugin marketplace add $raiz --json
    if ($LASTEXITCODE -ne 0) { throw 'Não foi possível registrar a marketplace local.' }
}

& codex plugin add "$plugin@$marketplace" --json
if ($LASTEXITCODE -ne 0) { throw 'Não foi possível instalar o plugin.' }

if ($InstalarDependencias -or $Acervo) {
    $uv = Get-Command uv -ErrorAction SilentlyContinue
    if (-not $uv) { throw 'uv não foi encontrado para preparar as dependências do plugin.' }
    $raizPlugin = Join-Path $raiz 'plugins\magistratura-enam-br'
    Push-Location -LiteralPath $raizPlugin
    try {
        & $uv.Source sync --locked --no-dev
        if ($LASTEXITCODE -ne 0) { throw 'A preparação das dependências Python não foi concluída.' }
    }
    finally {
        Pop-Location
    }
}

if ($Acervo) {
    $estadoAcervo = Join-Path $pastaAcervo.FullName '.estudo-juridico'
    [void][System.IO.Directory]::CreateDirectory($estadoAcervo)
}

if ($Acervo -and -not $configExiste) {
    [void][System.IO.Directory]::CreateDirectory($dadosPlugin)
    $configuracao = [ordered]@{
        schema_version = '1.0.0'
        library_root = $pastaAcervo.FullName
        write_consent = $true
        excluded_directories = @('.git', '.estudo-juridico', 'node_modules')
        limits = @{ max_file_bytes = 2000000; max_result_chunks = 12 }
    } | ConvertTo-Json -Depth 4

    $arquivo = [System.IO.File]::Open($configAcervo, [System.IO.FileMode]::CreateNew)
    try {
        $utf8 = [System.Text.UTF8Encoding]::new($false)
        $bytes = $utf8.GetBytes($configuracao)
        $arquivo.Write($bytes, 0, $bytes.Length)
    }
    finally {
        $arquivo.Dispose()
    }
}
if ($Acervo) {
    Write-Host "Acervo local configurado em $configAcervo. As questões e tentativas serão gravadas na pasta indicada."
}

Write-Host "Plugin $plugin instalado. Abra uma nova tarefa no Codex para usar as skills."
