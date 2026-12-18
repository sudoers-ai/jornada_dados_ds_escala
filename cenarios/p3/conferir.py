# -*- coding: utf-8 -*-
"""Prova do chamado p3: as compras por mês são o total exato, não uma amostra."""
import duckdb

from liga import comum


def _referencia():
    arqs = comum.arquivos_dos_meses(6)
    return duckdb.sql(
        "SELECT month(CAST(ts AS DATE)) AS mes, "
        "count(*) FILTER (WHERE tipo_evento='compra') AS compras "
        "FROM read_csv(?, header=true) GROUP BY 1 ORDER BY 1",
        params=[arqs]).df()


def checar(resolver):
    ref = _referencia()
    try:
        got = resolver().copy()
    except Exception as e:                           # noqa: BLE001
        return [(False, "o resolver() quebrou: %s" % str(e).splitlines()[0][:120])]
    linhas = []
    cols_ok = {"mes", "compras"}.issubset(got.columns)
    linhas.append((cols_ok, "a tabela tem as colunas mes e compras"))
    if not cols_ok:
        return linhas
    got = got[["mes", "compras"]].copy()
    got["mes"] = got["mes"].astype(int); got["compras"] = got["compras"].astype(int)
    got = got.sort_values("mes").reset_index(drop=True)
    r = ref.copy(); r["mes"] = r["mes"].astype(int); r["compras"] = r["compras"].astype(int)
    r = r.sort_values("mes").reset_index(drop=True)
    tem = sorted(got["mes"].tolist()) == sorted(r["mes"].tolist())
    linhas.append((tem, "há uma linha para cada um dos %d meses" % len(r)))
    tg = int(got["compras"].sum()); tr = int(r["compras"].sum())
    linhas.append((tg == tr, "o total de compras bate: %s (esperado %s)" % (comum.milhar(tg), comum.milhar(tr))))
    if tem:
        m = got.merge(r, on="mes", suffixes=("_seu", "_ref"))
        difs = m[m["compras_seu"] != m["compras_ref"]]
        ok = difs.empty
        ex = ""
        if not ok:
            d = difs.iloc[0]
            ex = " (ex.: mês %d → seu %s, esperado %s)" % (int(d["mes"]), comum.milhar(d["compras_seu"]), comum.milhar(d["compras_ref"]))
        linhas.append((bool(ok), "as compras de cada mês batem com a referência%s" % ex))
    return linhas
