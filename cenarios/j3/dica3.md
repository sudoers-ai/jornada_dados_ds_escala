**Como resolver:** devolva só as 7 colunas da atividade. Uma agregação direta
no DuckDB já entrega o grão certo, sem arrastar colunas de evento:

```python
SELECT id_pessoa, CAST(ts AS DATE) AS dia,
       count(*) AS eventos,
       count(DISTINCT id_sessao) AS sessoes,
       count(DISTINCT device_id) AS aparelhos,
       sum(duracao_ms) AS duracao_ms,
       count(*) FILTER (WHERE tipo_evento='compra') AS compras
FROM read_csv(?, header=true) GROUP BY 1, 2
```
