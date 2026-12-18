# -*- coding: utf-8 -*-
"""
O clickstream da Liga Sudoers depois que ela cresceu.

O gerador canonico (liga_sudoers_gen.py) conhece 500 pessoas e uns 3 mil
eventos: cabe numa planilha. Aqui a Liga cresce. Em SEIS MESES (180 dias), de
uns 4 mil cliques por dia para uns 20 mil, o volume vai de caber no notebook a
nao caber mais. E sobre esse ponto que a disciplina e.

As pessoas de 1 a 500 sao AS MESMAS dos outros repositorios da Jornada: o
mesmo aparelho, a mesma UF, os mesmos aneis de fraude. As outras chegaram
depois, com a Liga crescendo.

Tudo e DETERMINISTICO: cada dia tem o proprio sorteio, semeado por
(semente, dia). Gerar so o dia 7, ou os 180 em paralelo, da os mesmos bytes.
E o que permite ao make conferir saber a resposta certa, e e o que faz a
medida da etapa 1 sair igual em qualquer maquina.
"""
from __future__ import annotations

import os
import random
import sys
from datetime import datetime, timedelta

import numpy as np
import pyarrow as pa

# O gerador canonico do universo Liga vem da familia de imagens (liga-base e
# acima o trazem em /opt/liga/gerador). Daqui so usamos a LOGICA que gera o
# clickstream novo (o geohash por UF) e as constantes do universo; os DADOS do
# universo (pessoas, aparelhos, aneis) vem do momento, lidos por gerador.momento.
for _p in ("/opt/liga/gerador", os.getenv("LIGA_GERADOR_DIR", "")):
    if _p and os.path.isdir(_p) and _p not in sys.path:
        sys.path.insert(0, _p)

from liga_sudoers_gen import (DIAS_HISTORICO, MODELOS_DISPOSITIVO, N_PESSOAS, SEMENTE,  # noqa: E402
                              UF_LEGITIMAS, _geo_da_uf)

from gerador.momento import ler_universo  # noqa: E402

HOJE = datetime(2026, 9, 1)            # a data de referencia: fixa, nunca now()
DIAS = DIAS_HISTORICO                  # 180 dias = 6 meses
MESES = 6
DIAS_POR_MES = DIAS // MESES           # 30
INICIO = HOJE - timedelta(days=DIAS)   # 05/03/2026

# A Liga cresce: de ~4 mil cliques/dia no comeco a ~20 mil no fim.
EVENTOS_NO_INICIO, EVENTOS_NO_FIM = 4_000, 20_000
CLIENTES_NO_FIM = 20_000
EVENTOS_POR_SESSAO = 5

# O orcamento de memoria para trabalhar, em MB. E a parte do limite do
# container (mem_limit, 2 GB) que sobra para o DataFrame depois do custo de
# ler o CSV (o read_csv chega a usar ~2,5x o tamanho final em memoria). A
# etapa 1 mede o footprint de cada volume contra este numero.
ORCAMENTO_MB = 600

TIPOS = np.array(["page_view", "busca", "ver_produto", "add_carrinho", "remove_carrinho", "checkout", "compra"])
PESO_TIPOS = np.array([0.34, 0.20, 0.28, 0.09, 0.03, 0.04, 0.02])
# a que horas a Liga compra: pouco de madrugada, pico a noite
PESO_HORA = np.array([2, 1, 1, 1, 1, 1, 2, 3, 4, 5, 5, 5, 6, 6, 5, 5, 5, 6, 7, 8, 9, 9, 7, 4], dtype=float)

COLUNAS = ["id_evento", "id_pessoa", "ts", "id_sessao", "tipo_evento", "id_produto", "categoria",
           "dispositivo", "device_id", "geohash", "duracao_ms"]


def data(dia: int) -> datetime:
    return INICIO + timedelta(days=dia)


def mes_do_dia(dia: int) -> int:
    """De 1 a 6: a que mes (bloco de 30 dias) o dia pertence."""
    return dia // DIAS_POR_MES + 1


def _crescer(a: float, b: float, dia: int) -> float:
    """De a (dia 0) ate b (ultimo dia), no mesmo ritmo percentual todo dia."""
    return a * (b / a) ** (dia / (DIAS - 1))


class Cadastro:
    """Quem sao os clientes e os produtos. Igual em todos os processos."""

    def __init__(self):
        u = ler_universo()
        rng = np.random.default_rng([SEMENTE, 10_000])
        n = CLIENTES_NO_FIM
        modelos, ufs = np.array(MODELOS_DISPOSITIVO), np.array(UF_LEGITIMAS)
        self.modelo = modelos[rng.integers(0, len(modelos), n + 1)].astype(object)
        self.uf = rng.integers(0, len(ufs), n + 1)
        self.device = np.char.add("d-", np.char.mod("%08x", rng.integers(0, 2 ** 32, n + 1))).astype(object)
        for p in u.pessoas:
            self.modelo[p["id"]] = p["dispositivo_padrao"]
            self.device[p["id"]] = p["device_id"]
            self.uf[p["id"]] = UF_LEGITIMAS.index(p["uf"])
        # os aneis de fraude: cinco contas, um aparelho so
        self.anel_device, self.anel_modelo = self.device.copy(), self.modelo.copy()
        self.em_anel = np.zeros(n + 1, dtype=bool)
        for anel in u.aneis_fraude:
            for m in anel["membros"]:
                self.em_anel[m] = True
                self.anel_device[m], self.anel_modelo[m] = anel["device_id"], anel["dispositivo"]
        self.categoria = np.array([""] + [p["categoria"] for p in u.produtos], dtype=object)
        rnd = random.Random(SEMENTE)
        self.geo = np.array([[_geo_da_uf(uf, rnd)[0] for _ in range(300)] for uf in UF_LEGITIMAS], dtype=object)


def eventos_do_dia(dia: int, c: Cadastro) -> dict:
    """As colunas do dia, como arrays, ordenadas pelo relogio."""
    rng = np.random.default_rng([SEMENTE, dia])
    d = data(dia)
    fim_de_semana = 1.25 if d.weekday() >= 5 else 1.0
    n_sessoes = int(_crescer(EVENTOS_NO_INICIO, EVENTOS_NO_FIM, dia) * fim_de_semana / EVENTOS_POR_SESSAO)
    n_clientes = int(_crescer(N_PESSOAS, CLIENTES_NO_FIM, dia))

    # as sessoes: de quem, quando e com quantos eventos
    pessoa = rng.integers(1, n_clientes + 1, n_sessoes)
    hora = rng.choice(24, n_sessoes, p=PESO_HORA / PESO_HORA.sum())
    inicio = hora * 3600 + rng.integers(0, 3000, n_sessoes)
    tamanho = rng.integers(1, 2 * EVENTOS_POR_SESSAO, n_sessoes)
    no_anel = c.em_anel[pessoa] & (rng.random(n_sessoes) < 0.45)
    device = np.where(no_anel, c.anel_device[pessoa], c.device[pessoa])
    modelo = np.where(no_anel, c.anel_modelo[pessoa], c.modelo[pessoa])
    geo = c.geo[c.uf[pessoa], rng.integers(0, c.geo.shape[1], n_sessoes)]

    # os eventos de cada sessao
    s = np.repeat(np.arange(n_sessoes), tamanho)
    n = len(s)
    segundo = inicio[s] + rng.integers(0, 600, n)
    ordem = np.lexsort((s, segundo))
    s, segundo = s[ordem], segundo[ordem]
    produto = rng.integers(1, len(c.categoria), n)
    return {
        "id_evento": np.arange(1, n + 1, dtype=np.int64) + dia * 10_000_000,
        "id_pessoa": pessoa[s],
        "ts": np.datetime64(d, "s") + segundo.astype("timedelta64[s]"),
        "id_sessao": s,                       # vira texto em tabela()
        "tipo_evento": TIPOS[rng.choice(len(TIPOS), n, p=PESO_TIPOS)],
        "id_produto": produto,
        "categoria": c.categoria[produto],
        "dispositivo": modelo[s],
        "device_id": device[s],
        "geohash": geo[s],
        "duracao_ms": rng.integers(80, 45_000, n),
    }


def tabela(dia: int, e: dict) -> pa.Table:
    """O dia como uma tabela pronta para virar CSV."""
    prefixo = "s%s-" % data(dia).strftime("%Y%m%d")
    sessoes = np.array([prefixo + str(i) for i in range(int(e["id_sessao"].max()) + 1)], dtype=object)
    colunas = dict(e, id_sessao=sessoes[e["id_sessao"]],
                   ts=np.char.replace(np.datetime_as_string(e["ts"], unit="s"), "T", " ").astype(object),
                   tipo_evento=e["tipo_evento"].astype(object))
    return pa.table({k: pa.array(colunas[k]) for k in COLUNAS})


def resumo(dia: int, e: dict) -> dict:
    """A resposta certa do dia, calculada na origem (o make conferir usa)."""
    aparelhos = len(np.unique(e["device_id"].astype(str)))
    sessoes = len(np.unique(e["id_sessao"]))
    return {"dia": data(dia).strftime("%Y-%m-%d"), "mes": mes_do_dia(dia),
            "eventos": len(e["id_evento"]),
            "clientes": int(len(np.unique(e["id_pessoa"]))), "duracao_ms": int(e["duracao_ms"].sum()),
            "compras": int((e["tipo_evento"] == "compra").sum()), "sessoes": sessoes, "aparelhos": aparelhos}
