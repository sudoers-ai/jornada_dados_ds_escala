# A atividade recomeça do zero toda noite

**De:** Diego, da Engenharia de Dados

A gente mantém o **total de eventos acumulado por cliente** (quantos eventos
cada cliente já teve, somando todos os dias). Hoje esse total é **recalculado do
zero todo dia**, relendo os seis meses inteiros — e ficou lento.

Quero que ele vire **incremental**: dado o estado atual e **só os eventos do dia
novo**, você produz o estado atualizado. O resultado tem que ser **igual** ao
recálculo completo — nem pode perder o que já estava, nem recomeçar. Vou
reproduzir vários dias, um a um, e conferir contra o recálculo cheio.

O script está em `chamados/s3.py`, na função `resolver(estado, eventos_do_dia)`:
recebe o estado (um dicionário `id_pessoa -> eventos_acumulados`, começa vazio)
e o DataFrame de eventos do dia (com `id_pessoa`), e devolve o novo estado.

**Resolvido quando:** aplicando dia a dia, o estado acumulado bate, a cada dia,
com o total recalculado sobre todos os dias vistos até ali.
