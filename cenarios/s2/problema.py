# -*- coding: utf-8 -*-
"""
Chamado s2 - "Um aparelho está em muitas contas, e a contagem quebra".

A tarefa: contas distintas (id_pessoa) por aparelho (device_id).

Para o aparelho "quente" (muitos eventos) não pesar, o script olha só as
primeiras 50 linhas de cada aparelho antes de contar as contas distintas. Num
aparelho equilibrado isso não muda nada; no quente, as 50 primeiras linhas não
cobrem todas as contas, e a contagem sai baixa demais.

Corrija resolver(eventos): devolva as contas distintas certas de CADA aparelho,
sem jogar fora as linhas do aparelho quente.
"""


def resolver(eventos):
    # "trata" o aparelho quente cortando-o em 50 linhas -> perde contas
    amostra = eventos.groupby("device_id", group_keys=False).head(50)
    g = amostra.groupby("device_id")["id_pessoa"].nunique().reset_index()
    return g.rename(columns={"id_pessoa": "contas"})
