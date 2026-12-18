**Como resolver:** ancore a janela na própria data dos dados, não no relógio.
Pegue a maior data presente no clickstream e conte 30 dias para trás a partir
dela:

```python
-- no SQL do DuckDB:
WHERE dia > (SELECT max(CAST(ts AS DATE)) FROM ...) - INTERVAL 30 DAY
```

Assim o relatório sai idêntico em qualquer máquina e em qualquer dia.
