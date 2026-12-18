# -*- coding: utf-8 -*-
"""
Prova do chamado s3: o acumulado incremental bate, dia a dia, com o recálculo
completo. Confere o RESULTADO, não a velocidade.
"""
import numpy as np
import pandas as pd


def _dias():
    """Alguns dias determinísticos, com clientes que voltam (aparecem em vários)."""
    dias = []
    rng = np.random.default_rng(7)
    for d in range(5):
        # clientes de 1 a 30; alguns voltam todo dia, outros não
        n = 40 + d * 10
        pessoas = rng.integers(1, 31, size=n)
        dias.append(pd.DataFrame({"id_pessoa": pessoas}))
    return dias


def _recalculo(dias_ate_agora):
    todos = pd.concat(dias_ate_agora, ignore_index=True)
    s = todos.groupby("id_pessoa").size()
    return {int(p): int(n) for p, n in s.items()}


def checar(resolver):
    dias = _dias()
    linhas = []
    estado = {}
    for i, dia in enumerate(dias, start=1):
        try:
            estado = resolver(estado, dia.copy())
        except Exception as e:                       # noqa: BLE001
            return [(False, "o resolver() quebrou no dia %d: %s" % (i, str(e).splitlines()[0][:100]))]
        try:
            estado_norm = {int(k): int(v) for k, v in dict(estado).items()}
        except Exception:                            # noqa: BLE001
            linhas.append((False, "dia %d: o estado precisa ser um dicionário id_pessoa -> total" % i))
            return linhas
        esperado = _recalculo(dias[:i])
        ok = estado_norm == esperado
        ex = ""
        if not ok:
            for p in sorted(esperado):
                if estado_norm.get(p) != esperado[p]:
                    ex = " (ex.: cliente %d → seu %s, esperado %d)" % (p, estado_norm.get(p), esperado[p])
                    break
            if not ex:
                sobra = sorted(set(estado_norm) - set(esperado))
                if sobra:
                    ex = " (sobra o cliente %d, que não devia estar)" % sobra[0]
        linhas.append((bool(ok), "após o dia %d, o acumulado bate com o recálculo completo%s" % (i, ex)))
    return linhas
