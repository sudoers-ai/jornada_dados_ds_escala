**Como resolver:** faça blocos de 30 que não se encostam. Com a lista `arqs`
ordenada por data, a partição do mês `i` (de 1 a 6) é:

```python
parte = arqs[(i - 1) * 30 : i * 30]   # fim exclusivo: nenhum dia em duas partições
```

Assim os 180 dias ficam divididos em seis blocos justos, e a soma fecha com o
total.
