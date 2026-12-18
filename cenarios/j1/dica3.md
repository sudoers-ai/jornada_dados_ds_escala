**Como resolver:** não carregue tudo no pandas só para contar. Deixe o DuckDB
ler os CSVs direto do disco e agregar — ele lê em pedaços e usa pouca memória:

```python
import duckdb
from liga import comum
arqs = comum.arquivos_dos_meses(6)
return duckdb.sql(
    "SELECT month(CAST(ts AS DATE)) ... FROM read_csv(?, header=true) ...",
    params=[arqs]).df()
```

Conte `compras` como as linhas em que `tipo_evento = 'compra'`, agrupando pelo
mês (bloco de 30 dias desde 2026-03-05, ou o mês do calendário — a referência
usa o mês do calendário).
