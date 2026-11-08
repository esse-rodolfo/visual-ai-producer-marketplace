---
sessao: b62d9c35-9e5c-4a7e-80f8-db8802e58f74
maquina: DESKTOP-DUKLKHC
status: fechado
continua: 
---

# Handoff: rota de marca sai do higgsfield-brandkit e vai pro brand-designer

## O que aconteceu nesta sessão

Nasceu o plugin `brand-designer` (repo `~/Projects/brand-designer-marketplace`, v0.1.0, instalado em scope user). Ele assume logo, kit de marca e arte estática determinística (SVG e HTML renderizado pelo Edge, sem API de imagem). Decisão do Rodolfo em popup, 2026-11-08: visual-ai-producer fica só com a peça que precisa de imagem gerada por IA (mockup fotográfico, embalagem, merch, logo explorado por modelo, post com foto gerada).

Neste repo só entrou uma nota em `CHANGELOG.md`, seção `[Não lançado]`. Nenhuma skill, agente ou README foi alterado.

## O que falta (próxima release deste plugin)

1. `visual-ai-producer/skills/gerar-higgsfield/SKILL.md` linha 33: a linha da tabela `| Marca (paleta, logo, brandbook) | $H/higgsfield-brandkit/SKILL.md |` passa a mandar para `brand-designer`, deixando aqui só o caso "imagem de marca gerada por IA".
2. `visual-ai-producer/README.md` linha 16 cita `brandkit` na lista do que o agente faz; ajustar com a mesma fronteira.
3. `agents/visual-ai-producer.md`: acrescentar em `Fora de escopo:` o item "logo, kit de marca e arte estática determinística (use `brand-designer`)", no formato que o `ops-graph.py` do gravis-core lê.
4. Bump para 0.3.1 (ou 0.4.0 se mudar gatilho), tag, `claude plugin marketplace update`, regenerar o grafo (`PYTHONUTF8=1 PYTHONPATH=~/.claude/skills python ~/Projects/gravis-core/scripts/ops-graph.py`; o teto `TETO_REPORT` foi subido para 3450 hoje para caber o agente novo).

Plano completo da sessão: `C:\Users\Rodolfo\.claude\plans\https-github-com-kaankiziltug-logo-desig-hashed-emerson.md`.

## Skills sugeridas

- Nenhuma skill de terceiro. Seguir o CHANGELOG (Keep a Changelog pt-BR) e a convenção em `~/GravisVault/memory/project_agent_plugins_convention.md`.
- Para conferir a fronteira do outro lado, ler `~/Projects/brand-designer-marketplace/brand-designer/agents/brand-designer.md` e `skills/marca-convencoes/SKILL.md`.
