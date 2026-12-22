# -*- coding: utf-8 -*-
"""Prova do chamado j1: as compras por mês batem com a referência (6 meses)."""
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
    got = got[["mes", "compras"]].sort_values("mes").reset_index(drop=True)
    got["mes"] = got["mes"].astype(int); got["compras"] = got["compras"].astype(int)
    tem_meses = sorted(got["mes"].tolist()) == sorted(ref["mes"].astype(int).tolist())
    linhas.append((tem_meses, "há uma linha para cada um dos %d meses" % len(ref)))
    total_got = int(got["compras"].sum()); total_ref = int(ref["compras"].sum())
    linhas.append((total_got == total_ref,
                   "o total de compras bate: %d" % total_got if total_got == total_ref
                   else "o total de compras ainda não bate: veio %d" % total_got))
    if tem_meses:
        merged = got.merge(ref, on="mes", suffixes=("_seu", "_ref"))
        iguais = (merged["compras_seu"] == merged["compras_ref"]).all()
        linhas.append((bool(iguais), "as compras de cada mês batem com a referência"))
    return linhas
