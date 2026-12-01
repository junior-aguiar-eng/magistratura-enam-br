# Instalação

## Requisitos

- Codex com suporte a plugins;
- Git para a instalação pelo marketplace Git público;
- `uv` no `PATH` para executar o servidor MCP local de questões (o projeto fixa Python 3.14 em `.python-version`);
- uma nova tarefa do Codex após a instalação.

## Versão estável

A [release estável v0.8.2](https://github.com/junior-aguiar-eng/magistratura-enam-br/releases/tag/v0.8.2) inclui a correção dos botões de continuidade. Para instalar por tag em cada computador, execute:

```powershell
codex plugin marketplace add junior-aguiar-eng/magistratura-enam-br --ref v0.8.2
codex plugin add magistratura-enam-br@magistratura-enam-br
codex plugin list -m magistratura-enam-br --json
```

Confira `version: 0.8.2` e `enabled: true` na entrada do plugin instalado. Abra uma nova tarefa do Codex para carregar as skills atualizadas.

No Windows, também é possível instalar a partir de um ZIP descompactado em pasta permanente com `.\INSTALAR.ps1` na raiz do repositório. Use `.\INSTALAR.ps1 -InstalarDependencias` para preparar as dependências Python do plugin. A conexão privada do ChatGPT e a inicialização automática do túnel são opcionais e exigem configuração separada.

## Configurar o acervo local no Codex

No código atual do repositório, execute o instalador na raiz com uma pasta de estudo existente, que pode estar vazia:

```powershell
.\INSTALAR.ps1 -Acervo 'C:\Estudos\ENAM'
```

O comando prepara as dependências e cria `library-config.json` no diretório de dados do plugin, normalmente `%USERPROFILE%\.codex\plugins\data\magistratura-enam-br-magistratura-enam-br`. Se `CODEX_HOME` estiver definido, ele é usado como base. O parâmetro `-Acervo` autoriza o registro local de questões e tentativas na pasta indicada. O instalador preserva a configuração anterior. Em uma nova tarefa no Codex, solicite uma questão para conferir o card. Para buscar nos Markdown da pasta, solicite também a primeira indexação.

## Conectar o ChatGPT

O Codex usa a configuração MCP local por `stdio`. O ChatGPT exige conexão remota; para este servidor privado, o [Secure MCP Tunnel](https://developers.openai.com/api/docs/guides/secure-mcp-tunnels) fornece essa conexão sem abrir porta de entrada. A instalação do plugin no Codex não demonstra que o app do ChatGPT esteja conectado, nem instala automaticamente nele uma habilidade global avulsa do Codex.

## Atualizar o cadastro do marketplace

Se o Codex informar que o nome do marketplace já está em uso com outra tag, branch ou pasta, remova o registro anterior com `codex plugin marketplace remove magistratura-enam-br`. Em seguida, execute os comandos da seção **Versão estável**. Essa troca de referência preserva os arquivos da biblioteca de estudo.

Para voltar à release de outubro, use `--ref v0.8.0` no cadastro e reinstale o plugin.

## Conferir o card no ChatGPT

Se o perfil do túnel aponta para um checkout, atualize também essa cópia e reinicie o servidor MCP que o túnel executa. Em uma conversa nova, peça ao app que reabra uma questão anteriormente respondida de forma incorreta. Clique em **Explique meu erro** e confira se a explicação se refere à alternativa marcada. Os demais botões e as opções disponíveis em cada estado estão descritos em [Questões interativas](questoes-interativas.md).
