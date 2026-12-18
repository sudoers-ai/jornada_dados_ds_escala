# -*- coding: utf-8 -*-
"""
Ferramentas da disciplina. Nos notebooks:

    from liga import medir, carregar_colunar, atividade_pandas, conferir, progresso

    medir(3)                   -> (linhas, memoria_mb) dos 3 primeiros meses, do jeito cru
    medir_colunar(6)           -> o mesmo, mas so com as colunas usadas e category
    carregar_colunar(6)        -> os 6 meses num DataFrame enxuto (cabe na memoria)
    atividade_pandas(df)       -> a analise: por cliente e por dia
    atividade_referencia(6)    -> a resposta certa (DuckDB), para comparar
    footprint_mb(df)           -> quanta memoria um DataFrame ocupa
    conferir(1)                -> confere a etapa 1
    progresso()                -> o seu placar
"""
import os

# O kernel do JupyterLab nasce na pasta do notebook (notebooks/), mas os caminhos
# dos notebooks (dados/, resultados/, saida/...) e a conferencia partem da raiz do
# repositorio. Ao importar a ferramenta, voltamos para a raiz: o que o notebook
# grava e o que o make conferir le ficam no mesmo lugar.
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from liga.comum import (atividade_pandas, atividade_referencia, carregar_colunar,  # noqa: F401
                        carregar_cru, footprint_mb, manifesto, medir, medir_colunar, orcamento_mb)
from liga.conferir import conferir            # noqa: F401
from liga.progresso import progresso          # noqa: F401
