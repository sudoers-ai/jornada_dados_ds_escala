# -*- coding: utf-8 -*-
"""
Prova do chamado s1: a regra de decisão acerta vários workloads.

A decisão certa (confere a DECISÃO, não a velocidade):
  - cabe na memória enxuta (memoria_colunar_mb <= orcamento_mb)  -> uma_maquina
  - não cabe na memória, mas cabe no disco da máquina e dá para ler aos pedaços
    (not precisa_tudo_em_memoria and disco_mb <= disco_maquina_mb) -> uma_maquina
  - caso contrário                                                -> distribuir
"""


def _certo(w):
    if w["memoria_colunar_mb"] <= w["orcamento_mb"]:
        return "uma_maquina"
    if (not w["precisa_tudo_em_memoria"]) and w["disco_mb"] <= w["disco_maquina_mb"]:
        return "uma_maquina"
    return "distribuir"


# workloads de teste: um por situação (e a resposta certa de cada um)
CASOS = [
    {"nome": "cabe na memória enxuta",
     "w": {"memoria_colunar_mb": 400, "orcamento_mb": 600, "disco_mb": 200,
           "disco_maquina_mb": 500000, "precisa_tudo_em_memoria": True}},
    {"nome": "grande no disco, mas lido seletivamente numa máquina",
     "w": {"memoria_colunar_mb": 5000, "orcamento_mb": 600, "disco_mb": 40000,
           "disco_maquina_mb": 500000, "precisa_tudo_em_memoria": False}},
    {"nome": "não cabe na máquina de jeito nenhum",
     "w": {"memoria_colunar_mb": 900000, "orcamento_mb": 600, "disco_mb": 2000000,
           "disco_maquina_mb": 500000, "precisa_tudo_em_memoria": False}},
    {"nome": "precisa de tudo na memória e não cabe",
     "w": {"memoria_colunar_mb": 50000, "orcamento_mb": 600, "disco_mb": 80000,
           "disco_maquina_mb": 500000, "precisa_tudo_em_memoria": True}},
    {"nome": "cabe folgado, arquivo pequeno",
     "w": {"memoria_colunar_mb": 50, "orcamento_mb": 600, "disco_mb": 30,
           "disco_maquina_mb": 500000, "precisa_tudo_em_memoria": True}},
]


def checar(resolver):
    linhas = []
    errados = []
    for caso in CASOS:
        esperado = _certo(caso["w"])
        try:
            r = resolver(caso["w"])
            dado = r["onde"] if isinstance(r, dict) else r
        except Exception as e:                       # noqa: BLE001
            return [(False, "o resolver() quebrou no caso '%s': %s" % (caso["nome"], str(e).splitlines()[0][:100]))]
        if str(dado).strip().lower() != esperado:
            errados.append((caso["nome"], dado, esperado))
    ok = not errados
    ex = ""
    if errados:
        n, d, e = errados[0]
        ex = " (ex.: '%s' → você: %s, certo: %s)" % (n, d, e)
    linhas.append((ok, "a regra acerta a decisão dos %d workloads%s" % (len(CASOS), ex)))
    linhas.append((ok, "distribui só quando o workload não cabe numa máquina"))
    return linhas
