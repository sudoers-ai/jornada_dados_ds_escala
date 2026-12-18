# Compramos um cluster ou não?

**De:** Teresa, diretora de Operações

Preciso decidir se a gente vai contratar um cluster. Em vez de
decidir no chute, quero uma **regra**: dado um workload (o tamanho dos dados, o
quanto cabe na memória enxuta, o orçamento da máquina, o espaço em disco e se o
algoritmo precisa de tudo na memória ao mesmo tempo), a regra diz se ele roda
**numa máquina só** ou se **precisa distribuir** (cluster).

A ideia é usar as **medições** da trilha, não o tamanho do arquivo no olho: um
arquivo grande no disco ainda pode caber numa máquina, lido de forma seletiva.
Vou rodar a sua regra em vários workloads da Liga antes de bater o martelo.

O script está em `chamados/s1.py`, na função `resolver(workload)`, que recebe
um dicionário com o workload e devolve `{"onde": "uma_maquina"}` ou
`{"onde": "distribuir"}`.

**Resolvido quando:** para cada workload que eu testar, `resolver()` dá a
recomendação certa — distribuir só quando realmente não cabe numa máquina.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Mitos e verdades no mundo dos dados](https://www.youtube.com/watch?v=z9XmbYXEZR8)
- [Um pouco sobre processamento massivo paralelo](https://medium.com/@aquino.vale/um-pouco-sobre-processamento-massivo-paralelo-5111ea82dfce) — artigo
<!-- videos:fim -->
