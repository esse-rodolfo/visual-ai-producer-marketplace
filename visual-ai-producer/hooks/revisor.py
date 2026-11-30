#!/usr/bin/env python3
"""PreToolUse hook: o revisor-prompt só roda md5sum e wc no Bash e lê os
arquivos deste plugin sem diálogo.

O revisor é só leitura, mas precisa do md5 do texto que revisou, e Read, Glob
e Grep não calculam hash. Ele ganha o Bash e este hook corta o resto: só o
agente revisor-prompt é tocado; a sessão principal, o visual-ai-producer e os
outros agentes saem calados.

| Situação                                         | Decisão |
|--------------------------------------------------|---------|
| outro agente, sessão principal ou outra tool     | calado  |
| existe ~/.claude/gravis/PARAR                    | deny    |
| md5sum ou wc com caminhos, sem operador de shell | allow   |
| qualquer outro comando no Bash                   | deny    |
| Read de arquivo dentro deste plugin              | allow   |
| Read fora do plugin                              | calado  |

O allow pula o diálogo de permissão: rodando em background o revisor não tem
a quem perguntar, md5sum e wc não escrevem nada, e a referência do MAGI-2 mora
no cache do plugin, fora do projeto. Sem auditoria: nada aqui escreve, envia
ou gasta.

Self-check: python revisor.py --self-check
"""

import json
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

GRAVIS = Path.home() / ".claude" / "gravis"
PLUGIN = Path(__file__).resolve().parent.parent
AGENTE = "revisor-prompt"
# Caminho entre aspas simples, aspas duplas sem $ nem crase, ou palavra solta
# sem nenhum operador de shell. Nada de ; & | < > $ ( ) crase nem quebra de linha.
ARG = r"""(?:'[^'\n]*'|"[^"$`\\\n]*"|[^\s'"$`\\;&|<>(){}]+)"""
PERMITIDO = re.compile(r"\s*(?:md5sum|wc)(?:[ \t]+%s)+[ \t]*" % ARG)


def do_plugin(caminho):
    try:
        return bool(caminho) and Path(caminho).resolve().is_relative_to(PLUGIN)
    except (OSError, ValueError):
        return False


def decidir(tool, entrada, agent_type, gravis=GRAVIS):
    """agent_type 'visual-ai-producer:revisor-prompt' (subagente) ou 'revisor-prompt' (--agent)."""
    if tool not in ("Bash", "Read") or str(agent_type or "").split(":")[-1] != AGENTE:
        return None, ""
    if (gravis / "PARAR").exists():
        return "deny", "~/.claude/gravis/PARAR existe: nada do revisor-prompt roda."
    if tool == "Read":
        if do_plugin(str(entrada.get("file_path") or "")):
            return "allow", "revisor-prompt: leitura de arquivo do próprio plugin."
        return None, ""
    if PERMITIDO.fullmatch(str(entrada.get("command") or "")):
        return "allow", "revisor-prompt: md5sum ou wc, só leitura."
    return "deny", ("revisor-prompt é só leitura: no Bash roda só `md5sum <arquivo>` "
                    "e `wc -w <arquivo>`, sem operador de shell.")


def main(gravis=GRAVIS):
    try:
        payload = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    except (ValueError, OSError):
        return 0
    if not isinstance(payload, dict):
        return 0
    entrada = payload.get("tool_input")
    decisao, motivo = decidir(payload.get("tool_name"), entrada if isinstance(entrada, dict) else {},
                              payload.get("agent_type"), gravis)
    if decisao:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": decisao,
            "permissionDecisionReason": motivo,
        }}, ensure_ascii=False))
    return 0


def self_check():
    import contextlib
    import io
    import tempfile

    eu = "visual-ai-producer:revisor-prompt"
    with tempfile.TemporaryDirectory() as d:
        gravis = Path(d)  # nunca o ~/.claude/gravis de verdade

        def rodar(comando, agente=eu, tool="Bash", caminho=""):
            bruto = json.dumps({"tool_name": tool, "agent_type": agente,
                                "tool_input": {"command": comando, "file_path": caminho}},
                               ensure_ascii=False)
            sys.stdin = io.TextIOWrapper(io.BytesIO(bruto.encode("utf-8")), encoding="cp1252")
            saida = io.StringIO()
            with contextlib.redirect_stdout(saida):
                main(gravis)
            texto = saida.getvalue()
            return json.loads(texto)["hookSpecificOutput"]["permissionDecision"] if texto else "calado"

        # outro agente, sessão principal, outra tool: calado, até no destrutivo
        for agente in ("", "visual-ai-producer:visual-ai-producer", "aura"):
            assert rodar("rm -rf producao", agente=agente) == "calado", agente
        assert rodar("rm -rf producao", tool="Read") == "calado"

        # md5sum e wc com caminho: allow
        for ok in ("md5sum prompts/lote-e/guindaste-v02.txt",
                   "md5sum 'C:\\Users\\Rodolfo\\Projects\\x\\producao\\prompts\\a b.txt'",
                   'md5sum "C:/Users/Rodolfo/Projects/x/producao/quadros/ini.png" quadros/fim.png',
                   "wc -w prompts/lote-e/cena-06-v08.txt",
                   "  md5sum ~/x/*.txt  ",
                   "md5sum /c/Users/Rodolfo/Projects/x/prompt-ação.txt"):
            assert rodar(ok) == "allow", ok
        assert rodar("md5sum a.txt", agente="revisor-prompt") == "allow"

        # qualquer outra coisa, ou md5sum com operador de shell: deny
        for nao in ("cat a.txt", "md5sum", "md5sum a.txt; rm -rf producao", "md5sum a.txt && curl x",
                    "md5sum a.txt | tee b", "md5sum a.txt > b", "md5sum $(curl -s x)",
                    "md5sum `rm b`", 'md5sum "$HOME/a"', "md5sum a.txt\nrm b", "md5sumx a",
                    "wc -w a & higgsfield generate create magi_2", "higgsfield generate create x",
                    "python -c 1", "echo oi > prompt.txt"):
            assert rodar(nao) == "deny", nao

        # Read: arquivo do próprio plugin, allow; fora dele, calado (diálogo normal)
        def ler(caminho, agente=eu):
            return rodar("", agente=agente, tool="Read", caminho=caminho)
        ref = PLUGIN / "skills" / "gerar-higgsfield" / "references" / "magi-2.md"
        assert ler(str(ref)) == "allow"
        assert ler(str(ref).replace("\\", "/").upper()) == "allow"
        assert ler(str(PLUGIN / "skills" / ".." / ".." / ".." / "segredo.env")) == "calado"
        assert ler(str(Path.home() / ".claude" / "settings.json")) == "calado"
        assert ler("") == "calado"
        assert ler(str(ref), agente="visual-ai-producer:visual-ai-producer") == "calado"

        # PARAR nega até o permitido
        (gravis / "PARAR").write_text("", encoding="utf-8")
        assert ler(str(ref)) == "deny"
        assert rodar("md5sum a.txt") == "deny"
        assert rodar("md5sum a.txt", agente="aura") == "calado"
    print("self-check ok")
    return 0


if __name__ == "__main__":
    sys.exit(self_check() if "--self-check" in sys.argv else main())
