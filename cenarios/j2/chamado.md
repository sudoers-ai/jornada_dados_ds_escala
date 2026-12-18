# O relatório dos últimos 30 dias muda a cada dia (com os mesmos dados)

**De:** Caio, analista de produto

Tenho um relatório que mostra **os eventos por dia nos últimos 30 dias** do
clickstream. O problema: ele dá números diferentes dependendo do dia em que eu
rodo — e os dados são os mesmos seis meses de sempre, que não mudam! Essa
semana ele voltou vazio.

Precisa sair **igual toda vez**, não importa a data de hoje, porque é esse
relatório que eu comparo mês a mês.

O script está em `chamados/j2.py`, na função `resolver()`, que devolve
`dia` e `eventos`.

**Resolvido quando:** `resolver()` devolve os mesmos 30 dias sempre — os 30
últimos dias que existem nos dados, e não contados a partir de hoje.
