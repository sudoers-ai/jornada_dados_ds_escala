# -*- coding: utf-8 -*-
"""
Chamado j1 - "O arquivo não abre no notebook".

A tarefa: devolver quantas COMPRAS a Liga teve em cada mês, nos 6 meses.

O notebook travava ao abrir os seis meses de uma vez. O "ajuste" abaixo foi
limitar a leitura para o notebook parar de travar — mas agora os números estão
errados, porque joga fora quase tudo.

Corrija a função resolver(): ela deve devolver um DataFrame com as colunas
'mes' (1 a 6, pelo mês do calendário) e 'compras' (o total do mês), lendo
TODOS os dados.
"""
import pandas as pd

from liga import comum


def resolver():
    # "ajuste para fazer abrir": lê só as primeiras 200 mil linhas do 1o arquivo
    arq = comum.arquivos_dos_meses(6)[0]
    df = pd.read_csv(arq, nrows=200_000)
    df["mes"] = pd.to_datetime(df["ts"]).dt.month
    compras = df[df["tipo_evento"] == "compra"]
    return compras.groupby("mes", as_index=False).size().rename(columns={"size": "compras"})
