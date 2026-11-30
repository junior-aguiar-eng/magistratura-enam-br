# Questões interativas

Cada questão é gerada dinamicamente pelo modelo, conforme o pedido e o material pertinente. Não existe banco estático de enunciados enviados previamente. A skill `estudar-direito-magistratura` governa a substância: caso concreto, dificuldade elevada, cinco alternativas, gabarito único, fundamento determinante e análise completa dos distratores.

O servidor MCP fornece capacidades operacionais: indexa Markdown autorizado, localiza trechos, cria a sessão, conserva o gabarito fora do navegador, renderiza o widget, corrige a alternativa e registra o histórico. A interface nunca substitui a verificação jurídica.

## Continuar o estudo após responder

| Botão | Quando aparece | O que pedir ao chat |
| --- | --- | --- |
| **Explique meu erro** | Após uma resposta incorreta | Explicar por que a alternativa marcada falha naquele caso. |
| **Aprofunde esta distinção** | Após um acerto ou erro | Desenvolver a distinção jurídica que decide a questão. |
| **Outra questão sobre este ponto** | Após a resposta ou a invalidação da questão | Preparar um novo exercício sobre o mesmo ponto. |

O clique confere o estado atual da sessão e envia o pedido à conversa. Se o aplicativo não oferecer envio de mensagens, o card apresenta o pedido para copiar e colar. Em uma questão invalidada, o pedido de outro exercício leva um aviso sobre o defeito da questão anterior.

## Fontes e cautela

A geração pode combinar a biblioteca local com fontes atuais. A ordem de autoridade é Planalto para legislação, STF e STJ para jurisprudência, seguida do acervo autorizado e de fontes jurídicas editoriais confiáveis como apoio. Fonte editorial não substitui a confirmação canônica.

Quando a atualização determinante não puder ser confirmada, a questão ainda pode ser apresentada com `source_status: caution` e aviso explícito de cuidado. O usuário consegue distinguir esse caso de uma questão apoiada em fontes atuais verificadas.

## Funcionamento nas duas superfícies

- **Codex:** o plugin inicia o MCP local por `stdio`; o fluxo textual só substitui o card interativo se a chamada MCP falhar explicitamente e não antecipa o gabarito.
- **ChatGPT:** um app privado acessa o mesmo MCP por Secure MCP Tunnel. O túnel deve estar em execução no Windows.

As respostas ficam em `.estudo-juridico/tentativas.jsonl`, e as questões em `.estudo-juridico/questoes.jsonl`. O índice e os eventos ficam na mesma subpasta. O servidor só grava quando `write_consent` está habilitado na configuração da biblioteca; os Markdown originais permanecem intactos.

## Inicialização no Windows

Após o teste manual, `scripts/install_local_service.ps1 ... -Confirm` registra uma tarefa de logon no Agendador de Tarefas do usuário atual, sem direitos administrativos. O instalador remove a antiga chave de inicialização em `HKCU\...\Run` durante a migração. `scripts/uninstall_local_service.ps1 -Confirm` remove apenas a tarefa e os auxiliares operacionais, preservando toda a biblioteca e o histórico.

A atualização automática do índice é opcional e independente do túnel. Depois da primeira indexação explícita, `scripts/install_index_sync.ps1` registra uma tarefa curta no login e a cada dez minutos: ela confere os hashes do acervo, só regrava o índice se algo mudou e encerra. Não mantém um monitor de arquivos na memória, nem repara silenciosamente um índice ausente ou inválido. `scripts/uninstall_index_sync.ps1 -Confirm` remove apenas essa tarefa. A configuração está detalhada em `plugins/magistratura-enam-br/docs/chatgpt-local.md`.
