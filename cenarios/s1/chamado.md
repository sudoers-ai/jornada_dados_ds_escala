# Compramos um cluster ou não?

**De:** Diego, líder de dados

A diretoria quer saber se a gente precisa contratar um cluster. Em vez de
decidir no chute, quero uma **regra**: dado um workload (o tamanho dos dados, o
quanto cabe na memória enxuta, o orçamento da máquina, o espaço em disco e se o
algoritmo precisa de tudo na memória ao mesmo tempo), a regra diz se ele roda
**numa máquina só** ou se **precisa distribuir** (cluster).

A ideia é usar as **medições** da trilha, não o tamanho do arquivo no olho: um
arquivo grande no disco ainda pode caber numa máquina, lido de forma seletiva.
Vou rodar a sua regra em vários workloads da Liga antes de levar à diretoria.

O script está em `chamados/s1.py`, na função `resolver(workload)`, que recebe
um dicionário com o workload e devolve `{"onde": "uma_maquina"}` ou
`{"onde": "distribuir"}`.

**Resolvido quando:** para cada workload que eu testar, `resolver()` dá a
recomendação certa — distribuir só quando realmente não cabe numa máquina.
