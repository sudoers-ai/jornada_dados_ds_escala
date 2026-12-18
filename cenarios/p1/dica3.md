**Como resolver:** deixe um motor que lê do disco em um passo só juntar todas
as linhas de cada mês antes de contar (é esse "juntar" que o Spark faz com um
*shuffle*). Com o DuckDB, uma consulta direta sobre os CSVs já faz isso, sem
carregar tudo na memória:

```python
import duckdb
from liga import comum
arqs = comum.arquivos_dos_meses(6)
return duckdb.sql(
    "SELECT month(CAST(ts AS DATE)) AS mes, count(DISTINCT device_id) AS aparelhos "
    "FROM read_csv(?, header=true) GROUP BY 1 ORDER BY 1", params=[arqs]).df()
```
