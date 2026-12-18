# A atividade diária salva ocupa memória (e disco) demais

**De:** Diego, da Engenharia de Dados

A gente salva a **atividade diária por cliente** (eventos, sessões, aparelhos,
tempo e compras por cliente e por dia) para o time de fraude usar. O arquivo
que você gera está ocupando quase 10x o que devia, e, quando o time carrega no
pandas, estoura a memória.

Olhei de leve e parece que estão indo colunas que não são da atividade. Dá uma
enxugada: tem que ter só o que a atividade precisa.

O script está em `chamados/j3.py`, na função `resolver()`, que devolve a
atividade diária.

**Resolvido quando:** `resolver()` devolve só as colunas da atividade
(`id_pessoa`, `dia`, `eventos`, `sessoes`, `aparelhos`, `duracao_ms`,
`compras`), com os números certos, e o parquet fica pequeno.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Grandes Dados  O Gargalo da Sua Máquina Explicado](https://www.youtube.com/shorts/fvLcETEyRyE) — corte rápido
<!-- videos:fim -->
