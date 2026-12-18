# -*- coding: utf-8 -*-
"""Prova do chamado p1: os aparelhos distintos por mês batem com a referência."""
import duckdb

from liga import comum


def _referencia():
    arqs = comum.arquivos_dos_meses(6)
    return duckdb.sql(
        "SELECT month(CAST(ts AS DATE)) AS mes, count(DISTINCT device_id) AS aparelhos "
        "FROM read_csv(?, header=true) GROUP BY 1 ORDER BY 1",
        params=[arqs]).df()


def checar(resolver):
    ref = _referencia()
    try:
        got = resolver().copy()
    except Exception as e:                           # noqa: BLE001
        return [(False, "o resolver() quebrou: %s" % str(e).splitlines()[0][:120])]
    linhas = []
    cols_ok = {"mes", "aparelhos"}.issubset(got.columns)
    linhas.append((cols_ok, "a tabela tem as colunas mes e aparelhos"))
    if not cols_ok:
        return linhas
    got = got[["mes", "aparelhos"]].copy()
    got["mes"] = got["mes"].astype(int); got["aparelhos"] = got["aparelhos"].astype(int)
    got = got.sort_values("mes").reset_index(drop=True)
    r = ref.copy(); r["mes"] = r["mes"].astype(int); r["aparelhos"] = r["aparelhos"].astype(int)
    r = r.sort_values("mes").reset_index(drop=True)
    tem = sorted(got["mes"].tolist()) == sorted(r["mes"].tolist())
    linhas.append((tem, "há uma linha para cada um dos %d meses" % len(r)))
    if tem:
        m = got.merge(r, on="mes", suffixes=("_seu", "_ref"))
        difs = m[m["aparelhos_seu"] != m["aparelhos_ref"]]
        ok = difs.empty
        ex = ""
        if not ok:
            d = difs.iloc[0]
            ex = " (ex.: mês %d → seu %d, esperado %d)" % (int(d["mes"]), int(d["aparelhos_seu"]), int(d["aparelhos_ref"]))
        linhas.append((bool(ok), "os aparelhos distintos de cada mês batem entre os dois motores%s" % ex))
    return linhas
