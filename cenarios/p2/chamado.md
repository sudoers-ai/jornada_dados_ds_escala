# Os meses não somam o total depois que particionei os arquivos

**De:** Diego, da Engenharia de Dados

Para o relatório mensal ler mais rápido, separei o clickstream em **seis
partições, uma por mês** (blocos de 30 dias, na ordem das datas), e conto os
eventos de cada partição. O problema: **os seis meses somados não dão mais o
total geral** do clickstream — dá um pouco mais. Tem evento sendo contado em
dois meses.

Preciso que cada mês tenha os eventos certos e que a soma dos seis feche
exatamente com o total.

O script está em `chamados/p2.py`, na função `resolver()`, que devolve
`mes` (1 a 6) e `eventos`.

**Resolvido quando:** `resolver()` devolve os eventos de cada um dos 6 meses
batendo com a referência, e a soma dos seis igual ao total geral.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Como Spark Processa Dados  Particionamento é Essencial!](https://www.youtube.com/shorts/0MiaV2wY-gg) — corte rápido
<!-- videos:fim -->
