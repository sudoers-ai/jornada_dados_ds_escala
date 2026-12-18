# -*- coding: utf-8 -*-
"""
Aplica a RESPOSTA pronta de uma etapa:  make gabarito e=1

Serve para destravar e para o make testar-trilha. Ele produz os mesmos
arquivos que o aluno produziria (em resultados/ e saida/), a partir dos dados
deterministicos. Depois, confere.
"""
import os
import sys
import textwrap

import pandas as pd

from liga import comum
from liga.comum import C, F, R, RESULTADOS, SAIDA, V, manifesto
from liga.conferir import conferiu

ETAPAS = [1, 2, 3, 4]


def _escrever(caminho, texto):
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho, "w", encoding="utf-8") as fh:
        fh.write(textwrap.dedent(texto).lstrip("\n"))


def _gabarito1(m):
    linhas = [dict(meses=v["meses"], linhas=v["linhas"], memoria_mb=v["memoria_mb"], cabe=v["cabe"])
              for v in m["volumes"]]
    os.makedirs(RESULTADOS, exist_ok=True)
    pd.DataFrame(linhas).to_csv(os.path.join(RESULTADOS, "01_limite.csv"), index=False)
    limite = next((v["meses"] for v in m["volumes"] if not v["cabe"]), None)
    _escrever(os.path.join(RESULTADOS, "01_resposta.md"), """
        # O limite da máquina

        Medindo com df.memory_usage(deep=True), os seis meses de cliques só
        cabem no orçamento de %d MB até o mês %d. A partir do mês %s o DataFrame
        passa do orçamento, e carregar tudo de uma vez trava a máquina.

        A medida é a mesma em qualquer computador porque os dados são
        determinísticos (mesma semente, mesma data de referência) e o orçamento
        é o limite de memória do container, igual para todos. O que muda de
        máquina para máquina é só a velocidade, não o ponto em que o pandas para.
        """ % (m["orcamento_mb"], (limite or m["meses"]) - 1, limite))


def _gabarito2(m):
    ref = comum.atividade_referencia(m["meses"])
    os.makedirs(SAIDA, exist_ok=True)
    ref.to_parquet(os.path.join(SAIDA, "atividade.parquet"), index=False)
    cru = m["volumes"][-1]["memoria_mb"]
    _, colunar = comum.medir_colunar(m["meses"])
    pd.DataFrame([{"metrica": "cru", "memoria_mb": cru},
                  {"metrica": "colunar", "memoria_mb": colunar}]).to_csv(
        os.path.join(RESULTADOS, "02_memoria.csv"), index=False)


def _gabarito3(m):
    from pyspark.sql import SparkSession
    from pyspark.sql import functions as F2
    spark = (SparkSession.builder.appName("atividade_diaria").master("local[*]")
             .config("spark.driver.memory", "1g").config("spark.ui.showConsoleProgress", "false")
             .getOrCreate())
    spark.sparkContext.setLogLevel("ERROR")
    esquema = ("id_evento BIGINT, id_pessoa BIGINT, ts TIMESTAMP, id_sessao STRING, tipo_evento STRING, "
               "id_produto INT, categoria STRING, dispositivo STRING, device_id STRING, geohash STRING, "
               "duracao_ms BIGINT")
    arqs = comum.arquivos_dos_meses(m["meses"])
    eventos = spark.read.csv(arqs, header=True, schema=esquema)
    atividade = eventos.groupBy("id_pessoa", F2.to_date("ts").alias("dia")).agg(
        F2.count("*").alias("eventos"),
        F2.countDistinct("id_sessao").alias("sessoes"),
        F2.countDistinct("device_id").alias("aparelhos"),
        F2.sum("duracao_ms").alias("duracao_ms"),
        F2.count_if(F2.col("tipo_evento") == "compra").alias("compras"))
    atividade.write.mode("overwrite").parquet(os.path.join(SAIDA, "atividade_spark"))
    spark.stop()
    _escrever(os.path.join(RESULTADOS, "03_shuffle.md"), """
        # O dado que viaja

        O passo caro é o shuffle das agregações: os countDistinct de id_sessao
        e de device_id e o groupBy por (id_pessoa, dia). Para contar valores
        distintos de um cliente, o Spark precisa juntar num mesmo executor
        todas as linhas daquele cliente — e elas começam espalhadas pelos
        arquivos. Esse embaralhamento entre os executores (o Exchange no plano)
        é o que move os dados pela rede. O resultado é igual ao do pandas local
        porque a conta é a mesma; só a forma de executá-la muda.
        """)


def _gabarito4(m):
    orc = m["orcamento_mb"]
    cru = m["volumes"][-1]["memoria_mb"]
    _, colunar = comum.medir_colunar(m["meses"])
    linhas = [
        {"alternativa": "pandas_cru", "memoria_mb": cru, "cabe_no_orcamento": False,
         "distribui": False, "observacao": "simples, mas não cabe nos 6 meses"},
        {"alternativa": "pandas_colunar", "memoria_mb": round(colunar, 1), "cabe_no_orcamento": True,
         "distribui": False, "observacao": "cabe com colunas certas e category; limite é a RAM da máquina"},
        {"alternativa": "duckdb", "memoria_mb": "baixa", "cabe_no_orcamento": True,
         "distribui": False, "observacao": "roda em uma máquina, lê o que precisa do disco"},
        {"alternativa": "spark", "memoria_mb": "distribuída", "cabe_no_orcamento": True,
         "distribui": True, "observacao": "escala além de uma máquina; custo de shuffle e de operação"},
    ]
    os.makedirs(RESULTADOS, exist_ok=True)
    pd.DataFrame(linhas).to_csv(os.path.join(RESULTADOS, "04_matriz.csv"), index=False)
    _escrever(os.path.join(RESULTADOS, "04_recomendacao.md"), """
        # A recomendação

        Para o workload da Liga (seis meses de cliques, a atividade diária por
        cliente, recalculada todo dia numa máquina), a recomendação é **pandas
        colunar** ou **DuckDB**: os dois cabem no orçamento de %d MB e dão o
        mesmo resultado sem o custo de operar um cluster. O jeito ingênuo
        (pandas cru) foi descartado porque não cabe nos 6 meses (%d MB).

        O limite dessa escolha: ela vale enquanto os dados couberem numa
        máquina. Se o volume crescer muito além de seis meses, ou se a análise
        precisar de mais histórico de uma vez, aí sim o Spark compensa —
        aceitando o custo do shuffle e da operação do cluster. Distribuir é uma
        decisão de volume e de custo, não o ponto de partida.
        """ % (orc, int(cru)))


def aplicar(n):
    n = int(n)
    m = manifesto()
    if m is None:
        print("%s❌ Os dados ainda não foram gerados.%s Rode make subir." % (R, F))
        return False
    {1: _gabarito1, 2: _gabarito2, 3: _gabarito3, 4: _gabarito4}[n](m)
    print("%s✅ Etapa %d: resposta pronta aplicada.%s" % (V, n, F))
    return conferiu(n, silencioso=False)


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in [str(e) for e in ETAPAS]:
        print("uso: make gabarito e=N   (N de 1 a 4)")
        return 2
    return 0 if aplicar(sys.argv[1]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
