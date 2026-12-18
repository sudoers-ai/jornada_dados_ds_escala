# -*- coding: utf-8 -*-
"""
Chamado j3 - "A atividade diária salva ocupa memória demais".

A tarefa: a atividade por cliente e por dia (6 meses), com só as 7 colunas do
grão. O script agrega certo, mas arrasta device_id e geohash (texto de alta
cardinalidade) para dentro do resultado — por isso o parquet fica enorme.

Corrija resolver(): devolva SÓ id_pessoa, dia, eventos, sessoes, aparelhos,
duracao_ms, compras.
"""
import duckdb

from liga import comum


def resolver():
    arqs = comum.arquivos_dos_meses(6)
    # arrasta device_id e geohash (um por grupo): colunas que nao sao da atividade
    return duckdb.sql(
        "SELECT id_pessoa, CAST(ts AS DATE) AS dia, "
        "count(*) AS eventos, count(DISTINCT id_sessao) AS sessoes, "
        "count(DISTINCT device_id) AS aparelhos, sum(duracao_ms) AS duracao_ms, "
        "count(*) FILTER (WHERE tipo_evento='compra') AS compras, "
        "any_value(device_id) AS device_id, any_value(geohash) AS geohash "
        "FROM read_csv(?, header=true) GROUP BY 1, 2 ORDER BY 1, 2",
        params=[arqs]).df()
