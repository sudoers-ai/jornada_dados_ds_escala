# -*- coding: utf-8 -*-
"""
Chamado p2 - "Os meses não somam o total depois que particionei os arquivos".

A tarefa: eventos por mês (6 blocos de 30 dias), a partir dos 180 arquivos
diários, em ordem de data.

O script fatia os 180 arquivos em seis partições de um mês. Mas a conta da
borda não fechou: a soma dos seis meses dá MAIS que o total geral, porque um
dia cai em duas partições.

Corrija resolver(): as seis partições têm que ladrilhar os 180 dias sem sobrar
nem faltar nenhum. Devolva um DataFrame com 'mes' (1 a 6) e 'eventos'.
"""
import pandas as pd

from liga import comum


def resolver():
    arqs = comum.arquivos_dos_meses(6)          # 180 arquivos, um por dia, em ordem
    linhas = []
    for mes in range(1, 7):
        parte = arqs[(mes - 1) * 30: mes * 30 + 1]   # 30 dias... com um de sobra na borda
        eventos = sum(len(pd.read_csv(a, usecols=["id_evento"])) for a in parte)
        linhas.append({"mes": mes, "eventos": eventos})
    return pd.DataFrame(linhas)
