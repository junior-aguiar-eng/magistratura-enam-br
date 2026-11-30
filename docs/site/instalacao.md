# Instalação

## Requisitos

- Codex com suporte a plugins;
- Git para a instalação pelo marketplace Git público;
- `uv` no `PATH` para executar o servidor MCP local de questões (o projeto fixa Python 3.14 em `.python-version`);
- uma nova tarefa do Codex após a instalação.

## Versão estável

```powershell
codex plugin marketplace add junior-aguiar-eng/magistratura-enam-br --ref v0.8.0
codex plugin add magistratura-enam-br@magistratura-enam-br
```

A instalação é local por computador. Ela não é sincronizada automaticamente entre máquinas ou usuários.

A versão instalada pelo comando acima é `v0.8.0`, incluindo instruções MCP, contratos de saída, continuidade do card, estado visual, tema/fullscreen e auditor/calibrador de questões. A instalação não ativa tarefas agendadas nem indexa o acervo automaticamente.

No Windows, também é possível instalar a partir de um ZIP descompactado em pasta permanente com `.\INSTALAR.ps1` na raiz do repositório. Use `.\INSTALAR.ps1 -InstalarDependencias` para preparar as dependências Python do plugin. A conexão privada do ChatGPT e a inicialização automática do túnel são opcionais e exigem configuração separada.

O Codex usa a configuração MCP local por `stdio`. O ChatGPT exige conexão remota; para este servidor privado, o [Secure MCP Tunnel](https://developers.openai.com/api/docs/guides/secure-mcp-tunnels) fornece essa conexão sem abrir porta de entrada. A instalação do plugin no Codex não demonstra que o app do ChatGPT esteja conectado, nem instala automaticamente nele uma habilidade global avulsa do Codex.

## Instalar a versão 0.8.2 da branch

A tag `v0.8.0` instala a release de outubro. Para usar a correção dos botões de continuidade, selecione a branch que contém a versão 0.8.2.

```powershell
codex plugin marketplace add junior-aguiar-eng/magistratura-enam-br --ref codex/incrementos-mcp-calibracao
codex plugin add magistratura-enam-br@magistratura-enam-br
codex plugin list -m magistratura-enam-br --json
```

Na lista, confira a versão e o campo `enabled` do plugin instalado. Abra uma nova tarefa do Codex para carregar a atualização. Para voltar à release de outubro, selecione novamente a tag `v0.8.0` e reinstale o plugin. A mesma biblioteca pode ser usada nas duas versões.

## Conferir o card no ChatGPT

Se o perfil do túnel aponta para um checkout, atualize também essa cópia e reinicie o servidor MCP que o túnel executa. Em uma conversa nova, peça ao app que reabra uma questão anteriormente respondida de forma incorreta. Clique em **Explique meu erro** e confira se a explicação se refere à alternativa marcada. Os demais botões e as opções disponíveis em cada estado estão descritos em [Questões interativas](questoes-interativas.md).
