# -*- coding: utf-8 -*-
"""
Prova do chamado s2: as contas distintas por aparelho batem em vários casos,
inclusive com uma chave quente (skew). Confere o RESULTADO, não a velocidade.
"""
import numpy as np
import pandas as pd


def _casos():
    """Conjuntos determinísticos: equilibrado e com aparelho quente (skew)."""
    casos = []

    # 1) equilibrado: cada aparelho, uma conta, várias linhas
    rng = np.random.default_rng(1)
    dev = np.repeat([f"d-{i:04d}" for i in range(50)], 6)
    pes = np.repeat(np.arange(1, 51), 6)
    casos.append(("equilibrado", pd.DataFrame({"device_id": dev, "id_pessoa": pes})))

    # 2) um aparelho quente: 40 contas, milhares de eventos, com as primeiras
    #    linhas concentradas em poucas contas (o corte em 50 perde o resto)
    quente_pes = ([1] * 2000 + [2] * 2000 +
                  list(np.repeat(np.arange(3, 41), 50)))   # 38 contas com 50 cada
    linhas_q = pd.DataFrame({"device_id": "d-QUENTE", "id_pessoa": quente_pes})
    frios = pd.DataFrame({"device_id": [f"d-{i:04d}" for i in range(50)],
                          "id_pessoa": list(range(100, 150))})
    casos.append(("com aparelho quente", pd.concat([linhas_q, frios], ignore_index=True)))

    # 3) anéis: três aparelhos compartilhados por 5 contas cada, muitos eventos
    partes = []
    for a in range(3):
        contas = np.arange(a * 5 + 1, a * 5 + 6)
        partes.append(pd.DataFrame({"device_id": f"anel-{a}",
                                    "id_pessoa": np.repeat(contas, 300)}))
    casos.append(("anéis compartilhados", pd.concat(partes, ignore_index=True)))
    return casos


def _referencia(ev):
    g = ev.groupby("device_id")["id_pessoa"].nunique().reset_index()
    return g.rename(columns={"id_pessoa": "contas"})


def checar(resolver):
    linhas = []
    for nome, ev in _casos():
        ref = _referencia(ev).sort_values("device_id").reset_index(drop=True)
        try:
            got = resolver(ev.copy()).copy()
        except Exception as e:                       # noqa: BLE001
            return [(False, "o resolver() quebrou no caso '%s': %s" % (nome, str(e).splitlines()[0][:100]))]
        if not {"device_id", "contas"}.issubset(got.columns):
            linhas.append((False, "no caso '%s', a tabela precisa das colunas device_id e contas" % nome))
            continue
        got = got[["device_id", "contas"]].copy()
        got["contas"] = got["contas"].astype(int)
        got = got.sort_values("device_id").reset_index(drop=True)
        m = got.merge(ref, on="device_id", how="outer", suffixes=("_seu", "_ref"))
        difs = m[m["contas_seu"].fillna(-1) != m["contas_ref"].fillna(-1)]
        ok = difs.empty
        ex = ""
        if not ok:
            d = difs.iloc[0]
            ex = " (ex.: %s → seu %s, esperado %s)" % (d["device_id"], d["contas_seu"], d["contas_ref"])
        linhas.append((bool(ok), "caso '%s': as contas por aparelho batem%s" % (nome, ex)))
    return linhas
