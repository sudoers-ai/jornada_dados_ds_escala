# -*- coding: utf-8 -*-
"""Prova do chamado j3: só as 7 colunas da atividade, certas, e parquet pequeno."""
import io
import os
import tempfile

import duckdb
import pyarrow as pa
import pyarrow.parquet as pq

from liga import comum

COLUNAS = ["id_pessoa", "dia", "eventos", "sessoes", "aparelhos", "duracao_ms", "compras"]
LIMITE_MB = 40.0


def _referencia():
    arqs = comum.arquivos_dos_meses(6)
    return duckdb.sql(
        "SELECT id_pessoa, CAST(ts AS DATE) AS dia, count(*) AS eventos, "
        "count(DISTINCT id_sessao) AS sessoes, count(DISTINCT device_id) AS aparelhos, "
        "sum(duracao_ms) AS duracao_ms, count(*) FILTER (WHERE tipo_evento='compra') AS compras "
        "FROM read_csv(?, header=true) GROUP BY 1, 2 ORDER BY 1, 2",
        params=[arqs]).df()


def checar(resolver):
    try:
        got = resolver().copy()
    except Exception as e:                           # noqa: BLE001
        return [(False, "o resolver() quebrou: %s" % str(e).splitlines()[0][:120])]
    linhas = []
    so_atividade = list(got.columns) == COLUNAS or set(got.columns) == set(COLUNAS)
    extras = [c for c in got.columns if c not in COLUNAS]
    linhas.append((not extras, "só as 7 colunas da atividade (sobrando: %s)" % (", ".join(extras) or "nenhuma")))
    tem = set(COLUNAS).issubset(got.columns)
    linhas.append((tem, "as 7 colunas da atividade estão presentes"))
    if not tem:
        return linhas
    # tamanho do parquet (só as colunas da atividade)
    tmp = os.path.join(tempfile.gettempdir(), "j3_check.parquet")
    pq.write_table(pa.Table.from_pandas(got[COLUNAS], preserve_index=False), tmp)
    mb = os.path.getsize(tmp) / 1024 / 1024
    os.remove(tmp)
    linhas.append((mb <= LIMITE_MB, "o parquet ficou pequeno: %.1f MB (limite %.0f MB)" % (mb, LIMITE_MB)))
    # conteudo correto
    ref = _referencia()
    g = got[COLUNAS].copy(); g["dia"] = g["dia"].astype(str)
    r = ref.copy(); r["dia"] = r["dia"].astype(str)
    for c in ("id_pessoa", "eventos", "sessoes", "aparelhos", "duracao_ms", "compras"):
        g[c] = g[c].astype("int64"); r[c] = r[c].astype("int64")
    g = g.sort_values(["id_pessoa", "dia"]).reset_index(drop=True)
    r = r.sort_values(["id_pessoa", "dia"]).reset_index(drop=True)
    linhas.append((g.equals(r), "a atividade bate com a referência (cliente × dia)"))
    return linhas
