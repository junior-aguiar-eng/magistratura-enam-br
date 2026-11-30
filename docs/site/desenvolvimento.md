# Desenvolvimento

## Ambiente

O servidor usa Python 3.14 e o CI do widget usa Node.js 26. Na raiz do repositório, prepare o ambiente com o lockfile versionado.

```powershell
uv sync --project plugins/magistratura-enam-br --all-groups --locked
```

## Documentação principal

```powershell
uv run --project plugins/magistratura-enam-br --group docs zensical serve --config-file mkdocs.yml
uv run --project plugins/magistratura-enam-br --group docs zensical build --clean --config-file mkdocs.yml
```

## Fallback Material for MkDocs

```powershell
uv run --project plugins/magistratura-enam-br --group docs mkdocs serve --config-file mkdocs.yml
uv run --project plugins/magistratura-enam-br --group docs mkdocs build --strict --config-file mkdocs.yml --site-dir site-material
```

As dependências documentais ficam no grupo `docs` e não integram as dependências de execução do plugin. O `mkdocs.yml` é mantido compatível com os dois geradores.

## Validar o widget 0.8.2

Na pasta `plugins/magistratura-enam-br/web`, execute:

```powershell
npm ci
npm run lint
npm test -- --run
npm run build
npm audit --audit-level=moderate
```

O Vite gera `web/dist/index.html`, o arquivo autocontido que o servidor entrega ao cliente. Os testes cobrem os três botões em um catálogo sem `obter_questao` e o envio quando somente o canal OpenAI aceita mensagens. O teste no ChatGPT de 30/11/2026 confirmou o ciclo de **Explique meu erro** até a resposta sobre a alternativa marcada.

## Publicação do site documental

A publicação está desabilitada. O workflow privado apenas valida os dois builds e disponibiliza o artefato para usuários autorizados do repositório.
