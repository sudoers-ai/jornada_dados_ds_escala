# -*- coding: utf-8 -*-
"""
O que todo mundo usa: cores, caminhos, o manifesto e os ajudantes de dados.

Nada aqui depende de banco: a disciplina trabalha com ARQUIVOS (os CSVs do
clickstream em dados/bruto/eventos) e com tres motores — pandas, DuckDB e
Spark (local). As medidas saem iguais em qualquer maquina porque os dados sao
deterministicos (semente fixa, data de referencia fixa).
"""
import glob
import json
import os

import pandas as pd

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V, A, R, C, N, F = "\033[92m", "\033[93m", "\033[91m", "\033[90m", "\033[1m", "\033[0m"

DADOS = os.path.join(RAIZ, "dados")
BRUTO = os.path.join(DADOS, "bruto", "eventos")
MANIFESTO = os.path.join(DADOS, "manifesto.json")
RESULTADOS = os.path.join(RAIZ, "resultados")
SAIDA = os.path.join(RAIZ, "saida")

# as colunas que a analise de atividade realmente usa (as outras so ocupam memoria)
COLUNAS_USADAS = ["id_pessoa", "ts", "id_sessao", "device_id", "duracao_ms", "tipo_evento"]
# as colunas de texto que se repetem muito: viram "category" e encolhem
CATEGORIAS = ["tipo_evento"]


def milhar(n):
    return "{:,}".format(int(n)).replace(",", ".")


def manifesto():
    """O manifesto dos dados gerados, ou None se os dados ainda nao existem."""
    try:
        with open(MANIFESTO, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def orcamento_mb():
    m = manifesto()
    return m["orcamento_mb"] if m else None


def arquivos_dos_meses(meses):
    """Os CSVs dos primeiros N meses (30 dias cada), em ordem de data."""
    todos = sorted(glob.glob(os.path.join(BRUTO, "*.csv")))
    return todos[: meses * 30]


def footprint_mb(df):
    """Quanta memoria o DataFrame ocupa, em MB (contando o texto de verdade)."""
    return df.memory_usage(deep=True, index=False).sum() / 1024 / 1024


def medir(meses):
    """(linhas, memoria_mb) de carregar os primeiros N meses do jeito INGENUO
    (pd.read_csv sem dizer os tipos), SEM juntar tudo na memoria de uma vez:
    le um dia, soma o footprint e descarta. Assim a medida nunca trava a
    maquina, e sai igual a de quem tentasse juntar tudo."""
    linhas, mem = 0, 0.0
    for arq in arquivos_dos_meses(meses):
        df = pd.read_csv(arq)
        linhas += len(df)
        mem += footprint_mb(df)
    return linhas, round(mem, 1)


def carregar_cru(meses):
    """Junta os primeiros N meses num DataFrame so, do jeito ingenuo (tudo
    texto). CUIDADO: para volumes grandes isto e exatamente o que nao cabe.
    Use em volumes pequenos, para ver o problema."""
    return pd.concat([pd.read_csv(a) for a in arquivos_dos_meses(meses)], ignore_index=True)


def medir_colunar(meses, colunas=None, categorias=None):
    """(linhas, memoria_mb) de carregar os primeiros N meses do jeito ENXUTO
    (so as colunas usadas, texto repetido como category), somando dia a dia
    sem juntar tudo. E a medida da etapa 2."""
    colunas = colunas or COLUNAS_USADAS
    categorias = categorias or CATEGORIAS
    tipos = {c: "category" for c in categorias if c in colunas}
    linhas, mem = 0, 0.0
    for arq in arquivos_dos_meses(meses):
        df = pd.read_csv(arq, usecols=colunas, dtype=tipos, parse_dates=["ts"])
        linhas += len(df)
        mem += footprint_mb(df)
    return linhas, round(mem, 1)


def carregar_colunar(meses, colunas=None, categorias=None):
    """Le os primeiros N meses SO com as colunas que importam e com os tipos
    certos (texto repetido vira category). E a tecnica da etapa 2: a mesma
    analise, muito menos memoria."""
    colunas = colunas or COLUNAS_USADAS
    categorias = categorias or CATEGORIAS
    tipos = {c: "category" for c in categorias if c in colunas}
    partes = [pd.read_csv(a, usecols=colunas, dtype=tipos, parse_dates=["ts"]) for a in arquivos_dos_meses(meses)]
    df = pd.concat(partes, ignore_index=True)
    for c in categorias:
        if c in df.columns:
            df[c] = df[c].astype("category")
    return df


def atividade_pandas(df):
    """A analise da Liga: por cliente e por dia, quantos eventos, sessoes,
    aparelhos, tempo e compras. Recebe um DataFrame ja com ts em data/hora."""
    d = df.copy()
    d["dia"] = pd.to_datetime(d["ts"]).dt.date
    d["compra"] = d["tipo_evento"].astype(str) == "compra"
    out = d.groupby(["id_pessoa", "dia"], as_index=False, observed=True).agg(
        eventos=("id_pessoa", "size"),
        sessoes=("id_sessao", "nunique"),
        aparelhos=("device_id", "nunique"),
        duracao_ms=("duracao_ms", "sum"),
        compras=("compra", "sum"),
    )
    out["dia"] = out["dia"].astype(str)
    out["compras"] = out["compras"].astype("int64")
    return out.sort_values(["id_pessoa", "dia"]).reset_index(drop=True)


def atividade_referencia(meses=None):
    """A resposta certa da analise, calculada com DuckDB direto sobre os CSVs
    (pouca memoria, deterministica). E a referencia do make conferir."""
    import duckdb
    meses = meses or manifesto()["meses"]
    arqs = arquivos_dos_meses(meses)
    con = duckdb.connect()
    con.execute("SET threads=2")
    rel = con.execute(
        """SELECT id_pessoa,
                  CAST(ts AS DATE) AS dia,
                  count(*) AS eventos,
                  count(DISTINCT id_sessao) AS sessoes,
                  count(DISTINCT device_id) AS aparelhos,
                  sum(duracao_ms) AS duracao_ms,
                  count(*) FILTER (WHERE tipo_evento = 'compra') AS compras
           FROM read_csv(?, header=true)
           GROUP BY 1, 2
           ORDER BY 1, 2""", [arqs]).df()
    rel["dia"] = rel["dia"].astype(str)
    for c in ("eventos", "sessoes", "aparelhos", "duracao_ms", "compras"):
        rel[c] = rel[c].astype("int64")
    return rel.reset_index(drop=True)
