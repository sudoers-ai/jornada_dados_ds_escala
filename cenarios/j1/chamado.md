# O arquivo não abre no notebook

**De:** Marina, analista de marketing

Oi! Eu preciso de um número simples: **quantas compras a Liga teve em cada
mês**, nos seis meses de clickstream. Fiz um script, mas o notebook travava
toda vez que eu tentava abrir o arquivo — ficava "rodando" e não voltava.

Um colega me passou um ajuste para "fazer abrir", e agora até roda, mas os
números ficaram pequenos demais: dezembro inteiro deu menos compras que um dia
normal. Tem algo errado com o jeito de ler o arquivo.

O script está em `chamados/j1.py`, na função `resolver()`, que devolve uma
tabela com `mes` e `compras`.

**Resolvido quando:** `resolver()` devolve as compras certas de cada um dos 6
meses — lendo todos os dados, e não só um pedaço.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Grandes Dados  O Gargalo da Sua Máquina Explicado](https://www.youtube.com/shorts/fvLcETEyRyE) — corte rápido
<!-- videos:fim -->
