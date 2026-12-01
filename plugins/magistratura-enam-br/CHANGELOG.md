# Changelog

## [Não publicado]

- Vincula validação, limite de bytes, hash, metadados e decodificação de cada Markdown ao mesmo descritor seguro; rejeita trocas por redirecionamentos externos, crescimento acima do limite e alterações durante a leitura.

## [0.8.2] — 2026-11-30

- O botão de continuidade mantém o foco do teclado enquanto o pedido está em andamento. Ativá-lo novamente durante o envio mantém um único pedido.
- Os três botões de continuidade recuperam a questão com a ferramenta presente nos catálogos anteriores. Quando o SDK oferece apenas ferramentas, o card também reconhece o canal de mensagens OpenAI.
- O card usa um novo endereço de recurso e continua atendendo os dois endereços anteriores. A compilação usa React 19.3, MCP Apps 2, TypeScript 7 e Vite 8.
- Atualiza o servidor para MCP 2.3 e renova as dependências Python de execução, testes e documentação para o ambiente Python 3.14.

## [0.8.1] — 2026-10-09

- Reutiliza em memória o índice e os trechos normalizados entre buscas, preservando texto, pontuação lexical, desempate e filtros; invalida o cache por identidade, tamanho e timestamps do índice, inclusive após substituição atômica.
- Orienta o ChatGPT a iniciar pedidos delimitados sem diagnóstico preliminar, buscar trechos específicos e ampliar a pesquisa quando necessário; preserva validação oficial, gabarito único e correção integral.
- Adiciona benchmark somente leitura e regressões de atualização, remoção e corrupção do índice; a medição local não comprova redução do tempo total no ChatGPT.
- Atualiza as dependências transitivas do widget `@modelcontextprotocol/sdk`, `proxy-addr` e `source-map-js` para corrigir alertas da auditoria npm detectados no CI de entrega.

## [0.8.0] — 2026-10-03

- Corrige a classificação de assertivas com marcadores arábicos, sem confundir anos ou um único marcador com formato numerado.
- Explicita a precedência da proteção pré-tentativa sobre síntese e `Base consultada`; exige regra pública de reutilização nas associações.
- Registra 12 capturas comparativas adicionais; a candidata explicitou reutilização em três associações. Controle e candidata passaram no cenário de fonte fornecida, sem demonstração de superioridade geral ou reprodução de busca web real.
- Adquire e cadastra 80 itens do ENAM 2026.1 Tipo 1 a partir do caderno e gabarito definitivo oficiais; exclui a questão 42 anulada. Classificações são rascunhos: zero itens elegíveis até revisão identificada e preenchimento das fontes jurídicas.
- Consolida os incrementos abaixo; revisão humana do benchmark e homologação visual no ChatGPT continuam gates separados da entrega da versão.

### Homologação, task 8

- Registra 42 capturas textuais reais (duas variantes, três sessões por caso), hashes/proveniência, rubrica posterior e revisão humana pendente; simulado sem corpus é controle negativo, sem calibração empírica.
- Valida o MCP stdio em sessão efêmera do Codex CLI e o estudo de anexo sintético no ChatGPT com instruções fornecidas manualmente; separa protocolo, instalação e apresentação visual.
- Documenta gates Python/web/documentação, limites do benchmark e pendências de conexão/card/corpus/revisão humana; a proposta registrada na task foi consolidada nesta versão, com rollback v0.7.5.
- Corrige a aprovação indevida de gabarito explícito com letra seguida de justificativa no corpo/cabeçalho; preserva controles de artigos/conjunções e acrescenta regressões da revisão integral.

### Incrementos pedagógicos, task 7

- Adiciona registro de corpus por edição/caderno e perfil descritivo somente leitura, com origem/hash/gabarito definitivo, revisão identificada e cobertura de cadastro/classificação/elegibilidade.
- Exclui anuladas, pendências, gabarito não definitivo e classificações incompletas/divergentes sem resolução; preserva revisões e dificuldade editorial com autor/método, sem inferir acertos.
- Integra perfil recomputável ao auditor para comparação descritiva de formatos; rejeita inconsistência, distingue fixtures sintéticas e mantém resultado parcial sem chave completa no bloco.
- Documenta coleta oficial própria e perfil empírico pendente; amplia cenários e orientação de treino/simulado sem quotas, divisão 75/25 ou redução do padrão canônico.
- Recusa quebra de linha final em identidades de corpus/questão/revisão e exige hashes com exatamente 64 caracteres, impedindo contagem duplicada por identidade visual ambígua.

### Incrementos MCP, task 6

- Adiciona auditor somente leitura de Markdown/JSON com preservação de duplicatas, validação de IDs/A–E, confronto de gabaritos e detecção de solução explícita.
- Separa erro estrutural, aviso editorial e checagem parcial; ausência de chave não recebe aprovação global. O schema rejeita status incompatível com erros ou cobertura explicitamente incompleta.
- Mede formatos, letras, extensão e absolutos com cobertura/denominador; padrões agregados exigem oito itens elegíveis e frequência superior a 75%, sem certificação jurídica ou quota empírica.
- Acrescenta CLI e regressões de arquivo vazio, formatos multilinha, Markdown estilizado, chaves contraditórias e preservação byte a byte das entradas; documenta privacidade dos relatórios e perfil ainda não validado.
- Recusa solução explícita no título e seções de correção estilizadas após alternativas; evita confundir artigos/conjunções com a letra de resposta em frases naturais.

### Incrementos MCP, task 5

- Ancora revisão, distinções e flashcards no material acessível; solicita recorte anterior ausente e explicita limites de notícia sem fundamentos e do modo acervo exclusivo.
- Define formatos `direto`, `numerado`, `vf` e `associacao`, com unicidade de combinações, ordem/reutilização explícitas e análise individual dos componentes após tentativa, inclusive no acerto.
- Orienta construção por soluções, matriz de dois eixos ou mesma conclusão com fundamentos distintos, sem proporções empíricas inventadas ou variedade obrigatória numa questão única.
- Transmite essas regras em `initialize.instructions` e conserva os campos existentes de sessão MCP.
- Acrescenta contratos e cenários Q11–Q17; versiona capturas sintéticas e rubrica posterior como candidata pendente de revisão humana, sem promover novas orientações a AGENTS.

### Incrementos MCP, task 4

- Restaura escolha pendente e abertura de painéis por snapshot visual com whitelist e vínculo de sessão; remove escolha respondida e limpa estado invalidado, sem persistir gabarito, correção, fontes ou modo de apresentação.
- Integra armazenamento opcional OpenAI, mantendo estado React quando indisponível, sem alterar o transporte das ferramentas.
- Adiciona fullscreen/retorno por clique no SDK MCP Apps e bridge legado, com modos negociados, bloqueio durante pedido, erro acessível e observação da apresentação confirmada pelo host.
- Anuncia inline/fullscreen na inicialização e nos recursos atual/legado; mantém as URIs compatíveis.
- Aplica tema e variáveis de estilo do host, respeita altura/áreas reservadas e oferece rolagem de conteúdo longo, foco visível e movimento reduzido.
- Acrescenta regressões de restauração, troca de sessão, recusa, notificações externas e ACK atrasado; regenera o HTML autocontido.
- Mantém retorno ao chat quando o host deixa somente inline disponível durante fullscreen e remove limite de altura anterior quando novas dimensões não o restringem.

### Incrementos MCP, task 3

- Adiciona `obter_questao` para consultar a projeção atual autorizada sem template de UI ou gravação; anuncia schema de sessão e visibilidade modelo/app.
- Oferece ações de continuidade após tentativa, com explicação de erro somente em erro e apenas pedido de nova questão quando invalidada; revalida estado antes do envio.
- Usa mensagens/contexto negociados no SDK e `sendFollowUpMessage` no bridge OpenAI, com texto copiável quando não há suporte a mensagens.
- Envia contexto mínimo por sessão sem gabarito, correção ou diagnóstico; bloqueia cliques duplicados e impede que operações antigas atualizem outro card. Falha de mensagem permite tentativa explícita.
- Verifica a sessão no adaptador antes de enviar mensagem, inclusive quando o host anuncia outra sessão e ainda não entregou seu resultado.
- Atualiza instruções MCP para revalidação pelo modelo, acrescenta testes de consulta, capacidades e concorrência e regenera o bundle.

### Incrementos MCP, task 2

- Centraliza negociação e lifecycle em `mcp-host.ts`, com preferência pelo SDK MCP Apps, fallback OpenAI anterior ao envio e transporte fixo por instância.
- Separa entrada de renderização e resultado validado, descarta `_meta` e preserva sessão/estado diante de notificações e respostas atrasadas.
- Consulta o estado por leitura após falha de confirmação, bloqueando repetição incerta e impedindo reenvio de mutação por outro transporte.
- Remove listeners, observer, frame e chamadas pendentes no fechamento; preserva resize e chamadas correlacionadas com progresso de aprovação.
- Encerra carregamento com aviso de falha quando o host cancela a execução ou entrega resultado inválido, sem revelar o payload recusado.
- Amplia o Vitest para arquivos `.ts` e `.tsx`, acrescenta cenários com SDK real e host simulado e regenera o bundle distribuído.
- Substitui `vite-plugin-singlefile`, cuja cadeia contém `braces` vulnerável sem versão corrigida, por um empacotador Vite restrito ao HTML do widget; testa JS/CSS/assets incorporados e escape de delimitadores HTML.

### Incrementos MCP, task 1

- Transmite instruções gerais em `initialize`, extraídas de bloco único na referência canônica; bloco ausente, vazio ou incompleto impede inicialização silenciosa sem orientações.
- Explicita `ui.visibility`: renderização e resposta para modelo/app, demais ferramentas para modelo, preservando annotations e o bridge legado.
- Publica schemas específicos nas oito ferramentas pelo SDK instalado, sem atualização de dependências ou alteração dos envelopes. Sessões derivam do contrato canônico e excluem a projeção privada; a correção continua condicionada à tentativa.
- Acrescenta regressões de discovery e chamadas MCP reais com biblioteca sintética, incluindo consentimento de indexação e ciclo de criação, resposta e invalidação.

## [0.7.5] — 2026-10-02

- Atualiza PyJWT para 2.15.1, pypdf para 6.19.0 e urllib3 para 2.8.0 no lockfile para tratar os alertas de dependências identificados durante a publicação.

- Consolida as candidatas 0.7.3 e 0.7.4 e atualiza as instruções de instalação por tag do repositório público.

- Registra tentativas MCP sem presumir erro específico, domínio, assistência ou versão da fonte; preserva retries e eventos antigos.
- Permite invalidação auditável após resposta, reconcilia histórico e exclui a atividade invalidada do perfil e dos relatórios reconstruídos.
- Corrige inicialização e chamadas do widget pelo SDK MCP Apps; apresenta fontes, exceções, armadilhas e estado invalidado.
- Reconstrói índices corrompidos somente com confirmação e valida a cobertura dos distratores e fontes de questões verificadas.
- Permite revisão identificada do benchmark e registra execuções com versões, sessão, saída, hashes e avaliação humana vinculada ao texto.

## [0.7.4] — candidata de branch, sem tag

- Adiciona `SINCRONIZAR_ACERVO.bat` para verificação manual do índice por duplo clique, sem tarefa agendada.
- Adiciona verificação pontual e opt-in do índice Markdown no Windows, no login e a cada dez minutos, sem monitor residente; mudanças são sincronizadas e índices ausentes ou inválidos não são reparados automaticamente.
- Exclui o estado operacional `.runtime` da verificação de integridade da árvore distribuível.

## [0.7.3] — candidata de branch, sem tag

- Acrescenta `diagnosticar_acervo` ao MCP para informar, sem escrita, os caminhos configurados e o estado estrutural do índice local.
- Alinha o contrato de documentos indexados ao Markdown aceito pelo indexador e preserva o título do arquivo quando um H1 não tem texto útil.
- Introduz oito casos sintéticos de benchmark jurídico com referência a fonte oficial, critérios de proporcionalidade e transferência e aprovação jurídica humana ainda pendente.
- Explicita o roteamento do treinador FGV externo e os limites distintos de Codex local e ChatGPT com conexão privada.

## [0.7.2] - 2026-09-22

- Sincroniza os guias de instalação e questões interativas com a configuração distribuída do MCP e do supervisor Windows.
- Documenta a quinta skill e os pré-requisitos do servidor local no README principal e no README do plugin.

## [0.7.1] - 2026-09-22

- Corrige o formato de `.mcp.json` exigido pelo Codex e valida sua estrutura no verificador de integração.
- Reconcilia o evento pedagógico em uma repetição idempotente quando a gravação da tentativa foi concluída e a do evento falhou.
- Restringe o transporte HTTP ao loopback e associa o supervisor apenas ao túnel iniciado com o perfil configurado.
- Acrescenta gates de instalação do plugin e de testes, build, lint e auditoria de dependências do widget ao CI.

## [0.7.0] - 2026-09-05

### Adicionado

- Servidor MCP local com indexação recursiva de Markdown, busca, sessões de questão, correção e histórico em JSONL.
- Widget interativo com gabarito validado no servidor e aviso explícito quando as fontes atuais não puderem ser confirmadas.
- Empacotamento para Codex por `stdio`, conexão privada com o ChatGPT e inicialização opcional no Windows em escopo do usuário.
- Supervisor idempotente do `tunnel-client`, iniciado pelo Agendador de Tarefas do Windows para não herdar o ciclo de vida do instalador, com recuperação do túnel após queda e política adicional de reinício da tarefa.
- Diretório operacional compartilhado `.runtime/startup`, ignorado pelo Git e visível ao contexto real do Agendador mesmo quando a instalação parte de um ambiente isolado.
- Widget alinhado ao payload atual do MCP Apps e publicado em nova URI para invalidar o cache visual do cliente.
- Metadados das ferramentas orientam pedidos de questão ao fluxo obrigatório de criação e renderização, em vez de resposta estática.
- URI visual anterior mantida como alias compatível durante a atualização do catálogo do ChatGPT.

### Segurança e privacidade

- Gabarito e fundamentos privados não são enviados ao navegador antes da tentativa.
- Credenciais, perfil do túnel e identidade operacional permanecem fora do repositório; a biblioteca autorizada continua local.

## [0.6.0] - 2026-09-05

- Despersonifica defaults e mantém especialização para bacharéis, Magistratura e ENAM.
- Integra dogmática, legislação e jurisprudência em sessões cumulativas.
- Especializa casos, objetiva, discursiva, oral, revisão, curadoria, planejamento e comparação.
- Evolui o perfil local para distinguir assistência, transferência, retenção e preferências declaradas.
- Separa leitura, gravação e exclusão do perfil por autorizações explícitas.

## [0.5.0] - 2026-09-04

### Adicionado

- Orquestração conversacional com ambientação exclusiva na jornada guiada e roteamento direto para pedidos específicos.
- Transições explícitas de continuidade, mudança, suspensão, retomada e encerramento, com preservação de pendências.
- Políticas `acervo_exclusivo`, `acervo_com_validacao_oficial` e `pesquisa_juridica_completa`, com registro fechado de fontes.
- Seis gatilhos de intenção distribuídos entre o cartão do plugin e as skills, respeitando o limite de três prompts da interface principal.
- Relatório comparativo da matriz comportamental `0.5.0`, com 54 execuções finais e amostra cega pareada.

### Alterado

- O clique genérico deixa de iniciar conteúdo arbitrário e apresenta o ambiente antes de pedir um único recorte.
- Mudanças de tema preservam modalidade; mudanças de modalidade preservam tema; referências incidentais não criam estado fictício.
- STF, STJ e Planalto permanecem fontes primárias; Dizer o Direito, JOTA e Thomson Reuters / Revista dos Tribunais são apoio editorial identificado.
- A documentação passa a explicar fluxos, fontes, defaults e limites de persistência sem expor contratos internos.

### Qualidade

- A matriz final não detectou regressão jurídica impeditiva em relação à `0.4.1`.
- A release não declara aumento de aprovação, retenção ou eficácia pedagógica fora das dimensões avaliadas.

## [0.4.1] - 2026-09-04

### Adicionado

- Identidade visual autoral com monograma `NJ` e paleta verde institucional.
- Site documental privado, com navegação, busca e build reproduzível por Zensical e Material for MkDocs.
- Workflow de validação da documentação sem publicação no GitHub Pages.

### Alterado

- Nome de apresentação para `Estudo Jurídico Avançado`, preservando o identificador técnico `magistratura-enam-br`.
- Dependências documentais isoladas do ambiente de execução do plugin.

## [0.4.0] - 2026-09-04

### Adicionado

- Acompanhamento unificado com roteamento entre cinco skills.
- Relatório local de tentativas, precisão, reincidência, retenção e confiança.
- Transporte rastreável de referências e fechamento confirmado de remediação.
- Avaliação pedagógica final com 48 execuções da versão candidata.

### Alterado

- Política fixa preservada como padrão, com adaptação somente em modo sombra e opt-in.
- Persistência documentada como local, opcional e sem memória automática.
- Casos pedagógicos subespecificados receberam fixtures sintéticas explícitas.

Todas as alterações relevantes deste plugin são registradas neste arquivo.

## 0.3.3 — 2026-09-04

- Eleva o requisito mínimo de `pypdf` para `6.16.1` e resolve o ambiente com `6.17.0`, corrigindo seis alertas moderados do Dependabot relacionados ao processamento de PDFs malformados ou adversariais.

## 0.3.2 — 2026-08-08

- Sincroniza a versão `0.3.2` entre manifesto, `pyproject.toml` e `uv.lock`, declara as capacidades efetivas do plugin e torna essas invariantes obrigatórias no verificador de integração.
- Substitui a instalação global com `pip --user` por `uv sync --no-dev` no ambiente isolado do plugin.
- Torna obrigatória a correção completa de questões objetivas mesmo após acerto, com resultado direto, fundamento determinante, aplicação às pistas do enunciado, exame individual dos distratores e distinção final útil para prova.
- Passa a tratar prova, caderno e correção-modelo aprovados pelo candidato como corpus de calibração do comportamento da skill, sem copiar redação nem conservar imprecisões jurídicas ou alegações empíricas sem fonte.
- Adiciona cenário e testes de contrato específicos para impedir correções telegráficas, omissão dos distratores e confusão entre Constituição jurídico-positiva e norma fundamental hipotética.
- Garante o fechamento dos workbooks da esteira em fluxos normais, erros e retornos antecipados, reduzindo o risco de bloqueio de planilhas no Windows.
- Centraliza em `conftest.py` a leitura de arquivos usada pelos testes de contrato e amplia os casos de sanitização contra fórmulas ocultas por whitespace.

## 0.3.1 — 2026-08-05

- Fixa a versão do Ruff como dependência de desenvolvimento (`uv add --dev ruff`) e troca `uvx ruff check .` por `uv run ruff check .` no workflow, eliminando a resolução flutuante da versão mais recente do Ruff a cada execução do CI — comportamento que já havia se mostrado não determinístico entre execuções.
- Corrige os apontamentos reais de lint expostos por essa fixação: variável ambígua `l` em `atualizar_esteira.py` e declarações múltiplas separadas por `;` em `test_schemas.py`.
- Marca como executáveis (`chmod +x`) os scripts com shebang que não tinham essa permissão no Git, resolvendo os alertas `EXE001` reportados pelo Ruff a partir da versão 0.16.

## 0.3.0 — 2026-08-03

- Torna canônico e obrigatório o padrão FGV/ENAM para questões objetivas, com trava de pré-emissão, matriz de construção e auditoria contra gabarito genérico, enunciado artificial, alternativas assimétricas e regra específica ignorada.
- Estende a sanitização de fórmulas de planilha (já aplicada na curadoria de precedentes) aos scripts da esteira de jurisprudência: `atualizar_esteira.py` (abas Entrada/Revisao/Remediacao/Semana/Config) e `preparar_itens_esteira.py` (CSV de itens) agora neutralizam valores iniciados em `=`, `+`, `-` ou `@` antes de gravá-los, fechando um vetor de injeção de fórmula ao abrir os artefatos no Excel.
- Padroniza a execução dos testes por `uv run python -m pytest`, evitando a falha do trampoline do `uv` em instalações Windows cujo caminho contém espaços.
- Move o workflow de validação para a raiz do repositório e fixa o diretório de trabalho no plugin, para que o GitHub Actions o descubra e execute a suíte correta.

## 0.2.4 — 2026-08-01

- Remove manifesto aninhado e obsoleto que mantinha a versão `0.2.2` em paralelo ao manifesto canônico.
- Cria documentação de entrada (`README.md`) e consolida o roteiro de manutenção em `CONTINUACAO.md`.
- Atualiza a documentação da esteira para incluir a aba `Remediacao` na interface estável.
- Passa a ignorar explicitamente o cache do Ruff.
- Corrige mensagem com codificação inválida no auditor de rastreabilidade e torna a validação documentada independente de caminho local.
- Adiciona validação contínua, contrato local do manifesto e cenários versionados de avaliação para curadoria e questões.

## 0.2.3 — 2026-08-01

- Fixa o ambiente canônico em Python 3.14 e sincroniza `pyproject.toml`, `.python-version` e `uv.lock`.
- Fortalece a validação do ciclo da esteira e elimina leitura duplicada do CSV inicial.
- Atualiza o verificador de integração e seus testes para a configuração atual.

## 0.2.2 — 2026-07-27

- Publica a identidade visual do plugin e aperfeiçoa os contratos de curadoria, comparação e planejamento.
