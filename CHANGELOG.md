# Changelog

Formato [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/),
versionamento [SemVer](https://semver.org/lang/pt-BR/).

## [0.5.1] - 2026-11-29

Achados do primeiro teste do `revisor-prompt` (no `guindaste-v02.txt` da Tradebras, sem gasto).

### Corrigido

- O revisor não conseguia ler `references/magi-2.md`: o cache do plugin fica fora do projeto e o `Read` caía no diálogo de permissão, que em background é negado. O hook passa a liberar o `Read` de arquivo dentro do próprio plugin para o `revisor-prompt` (caminho resolvido, `..` e link para fora não passam); fora do plugin segue o fluxo normal.
- Item 7 do revisor cobrava `--mode std` no MAGI-2, que não tem `--mode`: a regra vale só para o Seedance.

### Alterado

- Hook renomeado de `hooks/revisor-bash.py` para `hooks/revisor.py`, com matcher `Bash|Read`.

## [0.5.0] - 2026-11-29

Revisor fixo de prompt, para a trava 6 não depender de quem orquestra lembrar
de chamar alguém.

### Adicionado

- Agente `revisor-prompt`: só leitura, lê o arquivo do prompt, a chamada, os quadros, o roteiro e as regras do projeto (marca de terceiro, rótulo, rosto, placa, wordmark, entrada só do cliente, forma do MAGI-2, frases que já custaram clipe) e devolve o bloco `REVISÃO DO PROMPT` com arquivo, md5, palavras, md5 dos quadros e veredito APROVADO, AJUSTAR ou REPROVADO, mais os achados com o trecho exato. Aponta a troca, não reescreve o texto.
- Hook `hooks/revisor-bash.py` (PreToolUse, Bash): o `revisor-prompt` roda só `md5sum` e `wc`, sem operador de shell; o resto é negado e `~/.claude/gravis/PARAR` nega tudo dele. A sessão principal e os outros agentes não são tocados. `--self-check` cobre os casos.

### Alterado

- Trava 6 do produtor: o revisor é o `visual-ai-producer:revisor-prompt`. O produtor para com a pendência de chamá-lo e só gera quando o pedido traz o bloco com `Veredito: APROVADO` e o `md5sum` do arquivo e dos quadros, conferido logo antes do job, bate com o bloco. Sem o bloco, com AJUSTAR, REPROVADO ou md5 diferente, devolve a pendência. A linha do `registro.md` cita veredito e md5.
- `Fora de escopo` do produtor ganha "revisar o próprio prompt (use `revisor-prompt`)"; publicar e gastar crédito viram um item só.
- `gerar-higgsfield`, `producao-visual`, `direcao-de-cena` e os READMEs apontam para o revisor fixo.

## [0.4.0] - 2026-11-29

Lições do vídeo do topo da Tradebras (lote E, 27 a 29/11).

### Adicionado

- Agente: trava 6, revisão antes do gasto. Prompt de clipe, e de quadro que custa crédito, passa por um segundo agente que não o escreveu e o Rodolfo lê o texto final. O produtor entrega texto, chamada e cotação e para; o job roda com o texto revisado sem mudar palavra (md5 conferido). O bloco `AUTORIZAÇÃO DO RODOLFO` não dispensa a trava.
- Agente: portão medido do clipe antes de mostrar (pontas, monotonia, fundo, cadência, janela do celular), com a falha relatada pela medida, sem arredondar.
- `gerar-higgsfield/references/magi-2.md`: chamada, custo, comportamento medido (crava a saída com 1 a 2 px, congela os últimos ~4 quadros, 25 q/s com um quase repetido por segundo, metamorfose do que difere no par, esteira sem quadro final, sem referência junto do par) e o formato de blocos rotulados, com a URL pública do guia.
- `direcao-de-cena`: com par de quadros vence o par (medir antes, escrever em metros e segundos); o par só difere no que se move, com a receita de composição local para objeto único; um movimento de câmera por clipe; seção com as frases que já custaram clipe.
- `producao-visual`: MAGI-2 na tabela de custo (2,5 por segundo, 1080p).

### Alterado

- Seedance `--mode fast` só prova a receita; o clipe final sai em `std` (`producao-visual` e `gerar-higgsfield`).
- Sequência de um job em `gerar-higgsfield` para no custo até a revisão; o passo 5 manda o clipe pelo portão.
- Trava 2: vídeo de banco serve só para descrever o movimento e não é baixado para o projeto.

## [0.3.1] - 2026-11-08

### Alterado

- A rota "Marca (paleta, logo, brandbook)" de `gerar-higgsfield/SKILL.md` (linha 33, `higgsfield-brandkit`) e a menção no README passam a apontar para o `brand-designer` (marca e peça determinística em SVG/HTML); aqui fica só a peça que precisa de imagem gerada por IA (mockup fotográfico, embalagem, merch, logo explorado por modelo).
- Agente: `Fora de escopo` ganha "logo, kit de marca e arte estática determinística em SVG ou HTML (use `brand-designer`)".
- README: a linha do brandkit vira imagem de marca por IA, com uma linha nova mandando logo, kit, brandbook e arte estática para o `brand-designer`.

## [0.3.0] - 2026-10-30

### Adicionado

- Seção "Autorização repassada pela Aura" no agente: bloco `AUTORIZAÇÃO DO RODOLFO` (fala literal, operação, alvo) vale como o Sim explícito; o que ficar fora do bloco volta como pendência.

## [0.2.0] - 2026-10-22

### Adicionado

- Skill `gerar-3d`: modelo 3D, textura e GLB por IA, pelo CLI ou pelas
  ferramentas `bl_generate_*` do conector, com a tabela de modelos e a trava
  de custo que vieram do `blender-manager` 0.7.0. O GLB vai para
  `producao/entregues/` e o `blender-manager` importa.

## [0.1.1] - 2026-10-22

### Corrigido

- Os scripts da biblioteca da O-Side rodam com `python -X utf8 -s`, a partir
  da pasta dela. Com `-I` eles não se acham (importam uns aos outros) e, sem
  UTF-8, o console do Windows quebra no primeiro `✓`.
- O doctor confere o lint do Seedance, que é o script que o agente usa, no
  lugar do `validate.py`, que é ferramenta de manutenção da biblioteca e
  falha com snapshot de especificação velho.

## [0.1.0] - 2026-10-22

### Adicionado

- Agente `visual-ai-producer`: direção artística e produção de imagem, vídeo
  e modelo 3D por IA. Cinco travas no corpo: custo antes e Sim depois, só foto
  do cliente como imagem de entrada, quadro aprovado antes do clipe, registro
  de cada job no projeto, e `higgsfield auth token` nunca.
- Skill `producao-visual`: pasta `producao/` no planning do projeto, nomes de
  arquivo, os três degraus de aprovação, tabela de custo medida em 22/10 e
  peso alvo para web.
- Skill `direcao-de-cena`: roteiro vira tabela de cenas, prompt de imagem e
  prompt de movimento por cena, personagem por imagem de referência.
- Skill `gerar-higgsfield`: router para o envelope em
  `~/.claude/plugins/data/`, que guarda a biblioteca de prompt da O-Side Media
  (MIT) e o pacote oficial `higgsfield-ai/skills`, fora do catálogo global.
- Setup e doctor cobrem o CLI, o envelope, o deny do comando que imprime o
  token, o MCP `higgsfield-blender` e a ausência de skill Higgsfield global.
