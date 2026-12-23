# -*- coding: utf-8 -*-
"""
Confere a documentacao e os notebooks. Roda sem Docker e sem os dados:

    python3 tests/conferir_docs.py

O que e conferido:
  1. todo link relativo e toda imagem citada nos .md e nos notebooks existe;
  2. todo `make <alvo>` citado existe no Makefile;
  3. todo `e=<etapa>` citado e uma etapa da trilha (0 a 4) e todo `c=<chamado>`
     citado e um chamado que existe (ou j1..s3 / 0);
  4. os notebooks estao SEM saida (o aluno os recebe limpos).
"""
import json
import os
import re
import sys
from urllib.parse import unquote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V, R, F = "\033[92m", "\033[91m", "\033[0m"
erros = []
IGNORAR = {".git", "saida", "resultados", "dados", "chamados", "diario",
           "node_modules", ".ipynb_checkpoints", "__pycache__"}


def ler(caminho):
    with open(os.path.join(RAIZ, caminho), encoding="utf-8") as fh:
        return fh.read()


def arquivos(ext):
    for raiz, pastas, nomes in os.walk(RAIZ):
        pastas[:] = [p for p in pastas if p not in IGNORAR]
        for n in nomes:
            if n.endswith(ext):
                yield os.path.relpath(os.path.join(raiz, n), RAIZ)


def textos():
    for md in arquivos(".md"):
        yield md, ler(md)
    for nb in arquivos(".ipynb"):
        cel = json.loads(ler(nb))["cells"]
        yield nb, "\n".join("".join(c["source"]) for c in cel if c["cell_type"] == "markdown")


# 1. links e imagens
n_links = 0
for arq, texto in textos():
    sem_codigo = re.sub(r"```.*?```", "", texto, flags=re.S)
    for alvo in re.findall(r"\]\(([^)\s]+)", sem_codigo):
        if re.match(r"(https?|mailto):", alvo) or alvo.startswith("#"):
            continue
        caminho = unquote(alvo.split("#")[0])
        destino = os.path.normpath(os.path.join(RAIZ, os.path.dirname(arq), caminho))
        n_links += 1
        if not os.path.exists(destino):
            erros.append("%s: link quebrado -> %s" % (arq, alvo))

# 2 e 3. make, etapas e chamados (os alvos vem do Makefile e do liga.mk)
_mkfiles = ["Makefile"] + [f for f in ("liga.mk",) if os.path.isfile(os.path.join(RAIZ, f))]
alvos_make = set()
for _mk in _mkfiles:
    alvos_make |= set(re.findall(r"^([a-zA-Z0-9_-]+):", ler(_mk), re.M))
CHAMADOS = {d for d in os.listdir(os.path.join(RAIZ, "cenarios"))
            if os.path.isfile(os.path.join(RAIZ, "cenarios", d, "chamado.md"))} | {"0", "<c>", "j1"}
ETAPAS = {str(n) for n in range(0, 5)} | {"N"}
n_make = 0
for arq, texto in textos():
    for alvo, resto in re.findall(r"\bmake ([a-z][a-z0-9_-]*)([^\n`|]*)", texto):
        if alvo in ("command", "git"):
            continue
        n_make += 1
        if alvo not in alvos_make:
            erros.append("%s: `make %s` nao existe no Makefile" % (arq, alvo))
        for e in re.findall(r"\be=(\w+)", resto):
            if e not in ETAPAS:
                erros.append("%s: `make %s e=%s`: a trilha vai da etapa 0 a 4" % (arq, alvo, e))
        for c in re.findall(r"\bc=([\w<>]+)", resto):
            if c not in CHAMADOS:
                erros.append("%s: `make %s c=%s`: chamado desconhecido" % (arq, alvo, c))

# 4. notebooks sem saida
n_nb = 0
for nb in sorted(arquivos(".ipynb")):
    n_nb += 1
    rodadas = [c for c in json.loads(ler(nb))["cells"]
               if c["cell_type"] == "code" and (c.get("execution_count") or c.get("outputs"))]
    if rodadas:
        erros.append("%s: tem %d celula(s) com saida; o aluno recebe os notebooks limpos" % (nb, len(rodadas)))

# o gabarito da trilha fica so no repositorio privado de provas -----------
for _raiz, _pastas, _nomes in os.walk(RAIZ):
    _pastas[:] = [p for p in _pastas
                  if p not in {".git", "__pycache__", "saida", "chamados", "node_modules", ".ipynb_checkpoints"}]
    for _n in _nomes:
        _rel = os.path.relpath(os.path.join(_raiz, _n), RAIZ)
        if any(p.startswith("gabarito") for p in _rel.split(os.sep)):
            erros.append("%s: o gabarito fica so no repositorio privado de provas" % _rel)
        elif _n == "Makefile" or _n.endswith((".py", ".sh", ".md", ".txt", ".ipynb", ".yml", ".mk")):
            with open(os.path.join(_raiz, _n), encoding="utf-8", errors="replace") as _fh:
                if re.search(r"make +gabarit[o]", _fh.read()):
                    erros.append("%s: ainda oferece o atalho de gabarito" % _rel)
with open(os.path.join(RAIZ, "Makefile"), encoding="utf-8") as _fh:
    if re.search(r"^gabarit[o][\w-]*:", _fh.read(), re.M):
        erros.append("Makefile: o alvo de gabarito voltou ao curso")

print("links: %d   comandos make: %d   notebooks: %d" % (n_links, n_make, n_nb))
if erros:
    for e in erros:
        print("%s❌%s %s" % (R, F, e))
    print("%s%d problema(s).%s" % (R, len(erros), F))
    sys.exit(1)
print("%s✅ Documentacao e notebooks consistentes.%s" % (V, F))
