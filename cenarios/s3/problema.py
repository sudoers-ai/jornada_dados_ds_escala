# -*- coding: utf-8 -*-
"""
Chamado s3 - "A atividade recomeça do zero toda noite".

A tarefa: manter o total de eventos acumulado por cliente, de forma INCREMENTAL
- somando o dia novo ao estado anterior.

O script abaixo calcula o dia novo e DEVOLVE SÓ ELE, jogando fora o estado
anterior. Com isso, a cada dia o acumulado vira só o do dia, e o que já tinha
sido somado some.

Corrija resolver(estado, eventos_do_dia): some o dia novo ao estado, para o
acumulado bater com o recálculo sobre todos os dias vistos.
"""


def resolver(estado, eventos_do_dia):
    hoje = eventos_do_dia.groupby("id_pessoa").size()
    return {int(pid): int(n) for pid, n in hoje.items()}   # esquece o estado anterior
