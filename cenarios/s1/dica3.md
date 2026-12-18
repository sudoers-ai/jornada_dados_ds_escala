**Como resolver:** troque o tamanho no disco pela regra das três perguntas:

```python
def resolver(w):
    if w["memoria_colunar_mb"] <= w["orcamento_mb"]:
        return {"onde": "uma_maquina"}
    if (not w["precisa_tudo_em_memoria"]) and w["disco_mb"] <= w["disco_maquina_mb"]:
        return {"onde": "uma_maquina"}
    return {"onde": "distribuir"}
```
