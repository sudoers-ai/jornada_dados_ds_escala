# -*- coding: utf-8 -*-
"""
Chamado j2 - "O relatório dos últimos 30 dias muda a cada dia".

A tarefa: eventos por dia nos ÚLTIMOS 30 DIAS do clickstream.

O script ancora a janela na data de HOJE da máquina (datetime.now()). Como os
dados vão só até agosto de 2026, hoje a janela cai fora e volta vazia — e, em
qualquer dia, o resultado mudaria com o relógio.

Corrija resolver(): a janela tem que ser os 30 últimos dias QUE EXISTEM nos
dados. Devolva um DataFrame com 'dia' e 'eventos'.
"""
from datetime import datetime, timedelta

import duckdb

from liga import comum


def resolver():
    arqs = comum.arquivos_dos_meses(6)
    fim = datetime.now()                      # <-- o relógio da máquina
    inicio = (fim - timedelta(days=30)).strftime("%Y-%m-%d")
    return duckdb.sql(
        "SELECT CAST(ts AS DATE) AS dia, count(*) AS eventos "
        "FROM read_csv(?, header=true) WHERE CAST(ts AS DATE) > CAST(? AS DATE) "
        "GROUP BY 1 ORDER BY 1",
        params=[arqs, inicio]).df()
