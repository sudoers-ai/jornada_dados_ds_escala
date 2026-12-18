# -*- coding: utf-8 -*-
"""
Chamado p3 - "Desde que passei a amostrar, os totais encolheram".

A tarefa: compras por mês, nos 6 meses, com o TOTAL EXATO.

Para caber na memória, o script lê uma amostra sistemática de ~10% das linhas
(uma a cada dez). A conta roda leve, mas as compras saem perto de um décimo do
real: amostra serve para estimar, não para um total exato.

Corrija resolver(): devolva as compras exatas de cada mês, sem precisar
carregar os seis meses inteiros na memória de uma vez.
"""
import pandas as pd

from liga import comum


def resolver():
    arqs = comum.arquivos_dos_meses(6)
    # amostra sistemática de ~10% (uma linha a cada dez), para caber na memória
    partes = [pd.read_csv(a, usecols=["ts", "tipo_evento"],
                          skiprows=lambda i: i > 0 and i % 10 != 0) for a in arqs]
    df = pd.concat(partes, ignore_index=True)
    df["mes"] = pd.to_datetime(df["ts"]).dt.month
    compras = df[df["tipo_evento"] == "compra"]
    return compras.groupby("mes", as_index=False).size().rename(columns={"size": "compras"})
