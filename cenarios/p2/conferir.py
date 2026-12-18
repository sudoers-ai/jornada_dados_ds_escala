# -*- coding: utf-8 -*-
"""Prova do chamado p2: eventos por mês batem, e os 6 somam o total geral."""
import pandas as pd

from liga import comum


def _referencia():
    """A verdade vem do manifesto: eventos por mês (bloco de 30 dias) e o total."""
    m = comum.manifesto()
    por = {}
    for d in m["por_dia"]:
        por[int(d["mes"])] = por.get(int(d["mes"]), 0) + int(d["eventos"])
    ref = pd.DataFrame([{"mes": k, "eventos": por[k]} for k in sorted(por)])
    return ref, int(m["total"]["eventos"])


def checar(resolver):
    ref, total = _referencia()
    try:
        got = resolver().copy()
    except Exception as e:                           # noqa: BLE001
        return [(False, "o resolver() quebrou: %s" % str(e).splitlines()[0][:120])]
    linhas = []
    cols_ok = {"mes", "eventos"}.issubset(got.columns)
    linhas.append((cols_ok, "a tabela tem as colunas mes e eventos"))
    if not cols_ok:
        return linhas
    got = got[["mes", "eventos"]].copy()
    got["mes"] = got["mes"].astype(int); got["eventos"] = got["eventos"].astype(int)
    got = got.sort_values("mes").reset_index(drop=True)
    tem = sorted(got["mes"].tolist()) == sorted(ref["mes"].tolist())
    linhas.append((tem, "há uma linha para cada um dos %d meses" % len(ref)))
    soma = int(got["eventos"].sum())
    linhas.append((soma == total, "os 6 meses somam o total geral: %s (esperado %s)"
                   % (comum.milhar(soma), comum.milhar(total))))
    if tem:
        m = got.merge(ref, on="mes", suffixes=("_seu", "_ref"))
        difs = m[m["eventos_seu"] != m["eventos_ref"]]
        ok = difs.empty
        ex = ""
        if not ok:
            d = difs.iloc[0]
            ex = " (ex.: mês %d → seu %s, esperado %s)" % (int(d["mes"]), comum.milhar(d["eventos_seu"]), comum.milhar(d["eventos_ref"]))
        linhas.append((bool(ok), "os eventos de cada mês batem com a referência%s" % ex))
    return linhas
