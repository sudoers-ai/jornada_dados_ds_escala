# -*- coding: utf-8 -*-
"""O seu placar na trilha:  make progresso  ou  progresso()"""
from liga.comum import A, C, F, N, V
from liga.conferir import TITULO, conferiu, examinar

ETAPAS = [1, 2, 3, 4]


def progresso():
    print()
    print("%sO seu placar%s" % (N, F))
    print()
    feitas = 0
    for n in ETAPAS:
        ok = conferiu(n)
        _, pend = examinar(n)
        if ok:
            estado = "%s✅ conferida%s" % (V, F)
            feitas += 1
        elif len(pend) < 2 and pend:
            estado = "%s⚠️  quase: make conferir e=%d%s" % (A, n, F)
        else:
            estado = "%s⏳ a fazer%s" % (C, F)
        print("  Etapa %d  %-24s %s" % (n, TITULO[n], estado))
    barra = "█" * feitas + "░" * (len(ETAPAS) - feitas)
    print()
    print("  %s  %d de %d etapas conferidas" % (barra, feitas, len(ETAPAS)))
    if feitas == len(ETAPAS):
        print("  %s🏁 Trilha completa. Siga para os chamados: make cenarios%s" % (V, F))
    print()


if __name__ == "__main__":
    progresso()
