# Um aparelho está em muitas contas, e a contagem quebra

**De:** Bianca, analista de segurança

Eu conto **quantas contas distintas usam cada aparelho** (`device_id`) para
achar anel de fraude. Na maioria dos aparelhos é uma conta só, e a conta roda
bem. Mas uns poucos aparelhos são usados por **muitas contas** (os anéis), e é
justamente neles que o número sai errado — a contagem de alguns aparelhos
"quentes" vem baixa demais.

Preciso que a contagem fique **certa em qualquer caso**, inclusive quando um
aparelho tem muita gente e muitos eventos. Como você lida com o aparelho quente
é sua escolha; o resultado é que tem que bater. Vou rodar a sua função em vários
conjuntos, do equilibrado ao bem desbalanceado.

O script está em `chamados/s2.py`, na função `resolver(eventos)`, que recebe um
DataFrame de eventos (com `id_pessoa` e `device_id`) e devolve `device_id` e
`contas`.

**Resolvido quando:** para cada conjunto que eu testar, `resolver()` devolve as
contas distintas certas de cada aparelho — inclusive dos quentes.
