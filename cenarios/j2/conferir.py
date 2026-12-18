# -*- coding: utf-8 -*-
"""Prova do chamado j2: os 30 últimos dias dos dados, estável e correto."""
import duckdb

from liga import comum


def _referencia():
    arqs = comum.arquivos_dos_meses(6)
    return duckdb.sql(
        "SELECT CAST(ts AS DATE) AS dia, count(*) AS eventos FROM read_csv(?, header=true) "
        "WHERE CAST(ts AS DATE) > (SELECT max(CAST(ts AS DATE)) FROM read_csv(?, header=true)) - INTERVAL 30 DAY "
        "GROUP BY 1 ORDER BY 1",
        params=[arqs, arqs]).df()


def checar(resolver):
    ref = _referencia()
    try:
        a = resolver().copy()
        b = resolver().copy()
    except Exception as e:                           # noqa: BLE001
        return [(False, "o resolver() quebrou: %s" % str(e).splitlines()[0][:120])]
    linhas = []
    cols_ok = {"dia", "eventos"}.issubset(a.columns)
    linhas.append((cols_ok, "a tabela tem as colunas dia e eventos"))
    if not cols_ok:
        return linhas
    def norm(df):
        df = df[["dia", "eventos"]].copy()
        df["dia"] = df["dia"].astype(str); df["eventos"] = df["eventos"].astype(int)
        return df.sort_values("dia").reset_index(drop=True)
    a, b = norm(a), norm(b)
    estavel = a.equals(b)
    linhas.append((estavel, "roda duas vezes e dá o mesmo resultado (não depende do relógio)"))
    r = ref.copy(); r["dia"] = r["dia"].astype(str); r["eventos"] = r["eventos"].astype(int)
    r = r.sort_values("dia").reset_index(drop=True)
    n_ok = len(a) == len(r)
    linhas.append((n_ok, "são %d dias (esperado %d)" % (len(a), len(r))))
    linhas.append((a.equals(r), "os dias e as contagens batem com os 30 últimos dias dos dados"))
    return linhas
