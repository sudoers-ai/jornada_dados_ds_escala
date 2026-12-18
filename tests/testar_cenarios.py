# -*- coding: utf-8 -*-
"""
Testa os chamados do dia a dia (cenarios/), do jeito que o aluno faria.

    make testar-cenarios            abre, reprova, pede as 3 dicas e desfaz cada chamado
    make testar-cenarios s=PASTA    e aplica PASTA/<c>.py (a certa) e confere que passa;
                                    antes, aplica cada PASTA/<c>.errada*.py e confere que reprova

As solucoes NAO ficam neste repositorio, que e publico. O estado do aluno
(.cenarios.json e a pasta chamados/) e guardado e devolvido no fim. Falha se um
chamado nao abre, se a conferencia passa sem resolver, se a solucao nao passa,
se uma solucao errada passa, ou se os dados mudaram.
"""
import contextlib
import io
import os
import re
import shutil
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga import cenarios                          # noqa: E402
from liga.comum import C, F, R, V, manifesto       # noqa: E402

ANSI = re.compile(r"\x1b\[[0-9;]*m")


def rodar(*args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        codigo = cenarios.main(list(args))
    linhas = [l.strip() for l in ANSI.sub("", buf.getvalue()).splitlines() if l.strip()]
    return codigo, (linhas[-1] if linhas else "")


def main():
    solucoes = sys.argv[sys.argv.index("--solucoes") + 1] if "--solucoes" in sys.argv else None
    total_antes = (manifesto() or {}).get("total")
    guarda = tempfile.mkdtemp()
    for nome in (".cenarios.json", "chamados"):
        origem = os.path.join(RAIZ, nome)
        if os.path.isdir(origem):
            shutil.copytree(origem, os.path.join(guarda, nome))
        elif os.path.isfile(origem):
            shutil.copy2(origem, guarda)

    erros = []

    def falhou(c, t):
        erros.append("%s: %s" % (c, t))
        print("  %s❌ %s: %s%s" % (R, c, t, F))

    try:
        rodar("abrir", "0")
        tem = cenarios.existentes()
        if not tem:
            falhou("-", "nenhum chamado em cenarios/")
        for c in tem:
            texto = cenarios.ler(c, "chamado.md")
            if not re.search(r"^\*\*De:\*\*", texto, re.M) or not texto.startswith("# "):
                falhou(c, "chamado.md sem '# Titulo' ou sem '**De:**'")
            for arq in ("dica1.md", "dica2.md", "dica3.md", "problema.py", "conferir.py"):
                if not os.path.isfile(os.path.join(cenarios.PASTA, c, arq)):
                    falhou(c, "falta cenarios/%s/%s" % (c, arq))
            if rodar("conferir", c)[0] == 0:
                falhou(c, "a conferência passou com o chamado fechado")
            cod, ultima = rodar("abrir", c)
            if cod != 0:
                falhou(c, "não abriu: " + ultima); continue
            cod, ultima = rodar("conferir", c)
            if cod == 0 or not ultima.startswith("❌"):
                falhou(c, "a conferência passou sem resolver (o problema)")
            else:
                print("  %s✅%s %s reprova o problema: %s%s%s" % (V, F, c, C, ultima, F))
            for n in range(1, 4):
                if rodar("dica", c)[0] != 0:
                    falhou(c, "make dica falhou na dica %d" % n)
            if solucoes:
                pasta = os.path.join(RAIZ, solucoes)
                destino = cenarios.arquivo_do_aluno(c)
                for errada in sorted(f for f in os.listdir(pasta)
                                     if f.startswith(c + ".errada") and f.endswith(".py")):
                    shutil.copyfile(os.path.join(pasta, errada), destino)
                    cod, ultima = rodar("conferir", c)
                    if cod == 0:
                        falhou(c, "a solução errada %s passou" % errada)
                    else:
                        print("  %s✅%s %s reprova %s: %s%s%s" % (V, F, c, errada, C, ultima, F))
                sol = os.path.join(pasta, c + ".py")
                if not os.path.isfile(sol):
                    falhou(c, "sem solução em %s" % sol); continue
                shutil.copyfile(sol, destino)
                cod, ultima = rodar("conferir", c)
                if cod != 0:
                    falhou(c, "a solução não passou: " + ultima)
                else:
                    print("  %s✅%s %s aprova a solução" % (V, F, c))
        rodar("abrir", "0")
        if (manifesto() or {}).get("total") != total_antes:
            falhou("-", "os dados do clickstream mudaram durante o teste")
    finally:
        rodar("abrir", "0")
        for nome in (".cenarios.json", "chamados"):
            alvo = os.path.join(RAIZ, nome)
            if os.path.isdir(alvo):
                shutil.rmtree(alvo)
            elif os.path.isfile(alvo):
                os.remove(alvo)
            salvo = os.path.join(guarda, nome)
            if os.path.isdir(salvo):
                shutil.copytree(salvo, alvo)
            elif os.path.isfile(salvo):
                shutil.copy2(salvo, alvo)
        shutil.rmtree(guarda, ignore_errors=True)

    print()
    if erros:
        print("%s❌ %d problema(s) nos chamados.%s" % (R, len(erros), F))
        return 1
    print("%s✅ %d chamado(s) testados%s.%s" % (V, len(tem), " com as soluções" if solucoes else "", F))
    return 0


if __name__ == "__main__":
    sys.exit(main())
