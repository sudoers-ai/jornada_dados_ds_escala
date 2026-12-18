# Os dois motores dão números diferentes

**De:** Bianca, analista de segurança

Preciso de uma coisa simples: **quantos aparelhos distintos** (o campo
`device_id`) a Liga teve em cada mês dos seis meses de clickstream. É o número
que a gente acompanha para achar conta falsa.

Rodei a mesma conta de dois jeitos. No Spark deu um valor; num script em pandas
que lê **dia a dia** (para o notebook não travar com os seis meses de uma vez)
deu outro, **muito maior** — em março o pandas diz mais de 13 mil aparelhos, e
eu sei que a Liga nem tinha tanta gente ativa assim no mês.

Os dados são os mesmos para os dois motores. Alguém pode olhar por que o
resultado não bate e deixar o número certo?

O script está em `chamados/p1.py`, na função `resolver()`, que devolve uma
tabela com `mes` e `aparelhos`.

**Resolvido quando:** `resolver()` devolve os aparelhos distintos de cada mês
batendo com a referência — o mesmo número que os dois motores deveriam dar.
