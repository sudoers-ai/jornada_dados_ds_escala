# -*- coding: utf-8 -*-
"""
Chamado s1 - "Compramos um cluster ou não?".

A tarefa: decidir, para cada workload, entre rodar numa máquina só
("uma_maquina") e distribuir num cluster ("distribuir").

O workload é um dicionário com:
    memoria_colunar_mb   - memória da análise já enxuta (colunas certas, tipos)
    orcamento_mb         - memória disponível na máquina
    disco_mb             - tamanho dos dados no disco
    disco_maquina_mb     - espaço em disco da máquina
    precisa_tudo_em_memoria - True se o algoritmo precisa de todas as linhas
                              residentes ao mesmo tempo (não dá para ler do disco
                              aos pedaços)

A regra ingênua abaixo decide só pelo TAMANHO NO DISCO: acima de 1 GB, manda
para o cluster. Com isso, ela recomenda cluster para dados que cabem tranquilo
numa máquina (enxutos na memória, ou lidos seletivamente do disco).

Corrija resolver(workload): distribua só quando o workload realmente não couber
numa máquina.
"""


def resolver(workload):
    if workload["disco_mb"] > 1000:
        return {"onde": "distribuir"}
    return {"onde": "uma_maquina"}
