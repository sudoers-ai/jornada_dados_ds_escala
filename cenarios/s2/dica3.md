**Como resolver:** conte as contas distintas sobre o conjunto inteiro, sem
cortar o aparelho quente:

```python
def resolver(eventos):
    g = eventos.groupby("device_id")["id_pessoa"].nunique().reset_index()
    return g.rename(columns={"id_pessoa": "contas"})
```

Se o quente pesar na prática, trate o desempenho (particionar, processar aos
pedaços e somar os distintos com cuidado) — mas nunca descartando linhas dele.
