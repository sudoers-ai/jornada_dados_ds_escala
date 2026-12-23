# -*- coding: utf-8 -*-
"""
Onde eu parei? Fiz certo?

    python -m liga.trilha status            -> make status
    python -m liga.trilha conferir N        -> make conferir e=N

Os dois olham o ESTADO do ambiente (os dados gerados, os arquivos que voce
produziu em resultados/ e saida/), e nao o que voce digitou. Nenhum deles
mexe no seu trabalho.
"""
import glob
import os
import sys
import urllib.request

from liga.comum import A, C, F, N, R, RAIZ, V, manifesto, milhar
from liga.conferir import ROTEIRO, TITULO, examinar, conferiu

ETAPAS = [1, 2, 3, 4]
CURTO = {1: "limite da máquina", 2: "antes de distribuir", 3: "dado que viaja", 4: "matriz"}
PORTA_JUPYTER = os.getenv("PORTA_JUPYTER") or "9161"


def jupyter_responde():
    try:
        with urllib.request.urlopen("http://localhost:8888/api", timeout=5) as r:
            return r.status == 200
    except Exception:                                   # noqa: BLE001
        return False


def notebooks():
    return sorted(glob.glob(os.path.join(RAIZ, "notebooks", "*.ipynb")))


def marca(feito):
    return "%s✅%s" % (V, F) if feito else "%s⬜%s" % (C, F)


# --------------------------------------------------------------------- conferir
def cmd_conferir(n):
    n = int(n)
    if n == 0:
        return _conferir0()
    saida, pend = examinar(n)
    print()
    print("%sConferindo a etapa %d - %s%s (%s)" % (N, n, TITULO[n], F, ROTEIRO[n]))
    print()
    print("\n".join(saida))
    print()
    if pend:
        print("%s❌ %d item(ns) a corrigir.%s O texto de cada ❌ diz o que fazer. Roteiro: %s"
              % (R, len(pend), F, ROTEIRO[n]))
        print("%s   🧭 Travou? Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve.\n"
              "   Leia o «Se deu errado» da etapa, rode make conferir e=%d para ver o que falta e peça ajuda na Recepção da Liga (o grupo em que você entra pelo link que o Cogno te envia\n"
              "   no privado ao entrar na Liga): cole essa saída e marque o Oráculo.\n"
              "   Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.%s"
              % (C, n, F))
        print()
        return 1
    seguinte = ROTEIRO[n + 1] if n < max(ETAPAS) else "cenarios/ (make cenarios)"
    print("%s✅ Etapa %d conferida.%s Roteiro seguinte: %s" % (V, n, F, seguinte))
    print()
    return 0


def _conferir0():
    print()
    print("%sConferindo a etapa 0 - Ambiente%s (README.md)" % (N, F))
    print()
    falhas = 0
    m = manifesto()
    if jupyter_responde():
        print("  %s✅%s JupyterLab responde: http://localhost:%s" % (V, F, PORTA_JUPYTER))
    else:
        print("  %s❌%s o JupyterLab não respondeu (make logs; se precisar, make consertar)" % (R, F)); falhas += 1
    if m:
        v = m["volumes"][-1]
        print("  %s✅%s clickstream gerado: %s eventos em %d dias (6 meses), de forma determinística"
              % (V, F, milhar(m["total"]["eventos"]), m["dias"]))
        print("  %s✅%s orçamento de memória: %d MB (o limite do container para a análise)" % (V, F, m["orcamento_mb"]))
    else:
        print("  %s❌%s os dados ainda não foram gerados (make carregar)" % (R, F)); falhas += 1
    nbs = notebooks()
    if len(nbs) == len(ETAPAS):
        print("  %s✅%s os %d notebooks da trilha estão na pasta notebooks/" % (V, F, len(ETAPAS)))
    else:
        print("  %s❌%s faltam notebooks na pasta notebooks/ (git checkout -- notebooks/)" % (R, F)); falhas += 1
    print()
    if falhas:
        print("%s❌ %d item(ns) a corrigir.%s Roteiro: README.md" % (R, falhas, F)); print(); return 1
    print("%s✅ Etapa 0 conferida.%s Roteiro seguinte: %s" % (V, F, ROTEIRO[1])); print()
    return 0


# --------------------------------------------------------------------- status
def cmd_status():
    print()
    m = manifesto()
    jup = jupyter_responde()
    print("  %sserviço%s  %s jupyter %s" % (N, F, (V + "●" + F) if jup else (R + "●" + F),
          "" if jup else C + "(make subir)" + F))
    if not m:
        print()
        print("  %s➡️  Os dados ainda não foram gerados.%s Rode make subir (ou make carregar)." % (N, F))
        print(); return 0
    print()
    feitas = {}
    for n in ETAPAS:
        feitas[n] = conferiu(n)
        print("  %d %-20s %s" % (n, CURTO[n], marca(feitas[n]) + (" conferida" if feitas[n] else "")))
    print()
    prox = next((n for n in ETAPAS if not feitas[n]), None)
    if prox is None:
        print("  %s🏁 Trilha completa.%s Siga para os chamados: make cenarios" % (V, F))
    else:
        print("  %s➡️  Continue na etapa %d - %s%s" % (N, prox, TITULO[prox], F))
        print("     roteiro:  %s" % ROTEIRO[prox])
        nb = sorted(glob.glob(os.path.join(RAIZ, "notebooks", "%02d_*.ipynb" % prox)))
        if nb:
            print("     notebook: %s   (no JupyterLab: http://localhost:%s)"
                  % (os.path.basename(nb[0]), PORTA_JUPYTER))
    print("  O detalhe de uma etapa, item por item: make conferir e=%s   (de 0 a 4)" % (prox or 4))
    print()
    return 0


def main():
    args = sys.argv[1:]
    if not args:
        return cmd_status()
    if args[0] == "status":
        return cmd_status()
    if args[0] == "conferir" and len(args) >= 2:
        return cmd_conferir(args[1])
    print("uso: python -m liga.trilha status | conferir N")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
