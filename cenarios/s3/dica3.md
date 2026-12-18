**Como resolver:** parta do estado que chegou e some o total do dia novo a cada
cliente:

```python
def resolver(estado, eventos_do_dia):
    novo = dict(estado)
    for pid, n in eventos_do_dia.groupby("id_pessoa").size().items():
        novo[int(pid)] = novo.get(int(pid), 0) + int(n)
    return novo
```
