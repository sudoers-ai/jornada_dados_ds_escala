**Como resolver:** o problema da memória não é ler tudo, é **carregar tudo de
uma vez no pandas**. Um motor que lê os CSVs do disco e agrega (DuckDB) conta
todas as linhas usando pouca memória — sem amostrar:

```python
import duckdb
from liga import comum
arqs = comum.arquivos_dos_meses(6)
return duckdb.sql(
    "SELECT month(CAST(ts AS DATE)) AS mes, "
    "count(*) FILTER (WHERE tipo_evento='compra') AS compras "
    "FROM read_csv(?, header=true) GROUP BY 1 ORDER BY 1", params=[arqs]).df()
```
