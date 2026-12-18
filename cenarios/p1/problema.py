# -*- coding: utf-8 -*-
"""
Chamado p1 - "Os dois motores dão números diferentes".

A tarefa: aparelhos (device_id) distintos por mês, nos 6 meses.

Para o notebook não travar com os seis meses de uma vez, o script lê um dia de
cada vez e vai somando os distintos de cada dia. Roda sem estourar a memória,
mas o número sai bem maior que o do outro motor.

Corrija resolver(): devolva um DataFrame com 'mes' e 'aparelhos', com os
aparelhos distintos certos de cada mês.
"""
import pandas as pd

from liga import comum


def resolver():
    por_mes = {}
    for arq in comum.arquivos_dos_meses(6):
        df = pd.read_csv(arq, usecols=["ts", "device_id"])
        df["mes"] = pd.to_datetime(df["ts"]).dt.month
        # distintos DO DIA, somados mês a mês
        for mes, n in df.groupby("mes")["device_id"].nunique().items():
            por_mes[int(mes)] = por_mes.get(int(mes), 0) + int(n)
    return pd.DataFrame({"mes": list(por_mes), "aparelhos": list(por_mes.values())})
