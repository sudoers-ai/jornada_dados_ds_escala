# -*- coding: utf-8 -*-
"""
Executa a trilha inteira do jeito que o aluno faria, mas aplicando o GABARITO
de cada etapa (a disciplina é teórica: o que o aluno produz são medidas e
decisões, e o gabarito produz os mesmos arquivos).

Ferramenta de quem MANTEM o repositorio:

    make testar-trilha

Para cada etapa, prova as DUAS regras:
  - com NADA feito, make conferir e=N REPROVA;
  - com o gabarito aplicado, PASSA.
Falha se qualquer uma das duas não valer.
"""
import os
import shutil
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.comum import C, F, R, V   # noqa: E402
from liga.conferir import ETAPAS_QUE_CONTAM, conferiu  # noqa: E402


def limpar():
    for p in ("resultados", os.path.join("saida", "atividade.parquet"),
              os.path.join("saida", "atividade_spark")):
        caminho = os.path.join(RAIZ, p)
        if os.path.isdir(caminho):
            shutil.rmtree(caminho, ignore_errors=True)
        elif os.path.isfile(caminho):
            os.remove(caminho)


def main():
    # --so-reprova (prova publica): so confere que cada etapa REPROVA com nada
    # feito; nao aplica o gabarito (nao revela a resposta pronta).
    so_reprova = "--so-reprova" in sys.argv
    if not so_reprova:
        from liga import gabarito       # vem do repositorio privado de provas
    erros = []
    print("Limpando os resultados do aluno (resultados/, saida/)...")
    limpar()
    for e in ETAPAS_QUE_CONTAM:
        if conferiu(e):
            erros.append("etapa %d passou com NADA feito (devia reprovar)" % e)
            print("  %s❌%s etapa %d passou sem nada feito" % (R, F, e))
        else:
            print("  %s✅%s etapa %d reprova com nada feito" % (V, F, e))
        if so_reprova:
            continue
        if not gabarito.aplicar(e):
            erros.append("etapa %d não passou com o gabarito" % e)
            print("  %s❌%s etapa %d não passou nem com o gabarito" % (R, F, e))
        else:
            print("  %s✅%s etapa %d passa com o gabarito" % (V, F, e))
    ok = True if so_reprova else conferiu("todas")
    print()
    if erros or not ok:
        for x in erros:
            print("%s❌%s %s" % (R, F, x))
        print("%s❌ Trilha com problema(s).%s" % (R, F))
        return 1
    if so_reprova:
        print("%s✅ Trilha: todas as etapas reprovam com nada feito.%s" % (V, F))
    else:
        print("%s✅ Trilha: todas as etapas reprovam com nada feito e passam com o gabarito.%s" % (V, F))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
