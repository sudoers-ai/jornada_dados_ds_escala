# -*- coding: utf-8 -*-
"""
Gera o clickstream em dados/bruto/eventos, um CSV por dia, e o manifesto com
a resposta certa de cada dia e o footprint (memoria em pandas) acumulado por
mes. Voce nao roda este arquivo direto: ele e chamado pelo `make subir` e
pelo `make carregar`.

Tudo determinista: a mesma semente da sempre os mesmos bytes. O manifesto
guarda contagens e somas que o `make conferir` e a prova de "dados iguais"
usam.
"""
import json
import os
import shutil
import sys
import time

import pandas as pd
from pyarrow import csv

from gerador import eventos as ev

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRUTO = os.path.join(RAIZ, "dados", "bruto")
PASTA = os.path.join(BRUTO, "eventos")
MANIFESTO = os.path.join(RAIZ, "dados", "manifesto.json")


def _footprint_do_csv(caminho):
    """O footprint em memoria de um CSV lido do jeito ingenuo: pd.read_csv sem
    dizer os tipos. E o que a etapa 1 mede. Soma as colunas (sem o indice),
    para ser aditivo entre dias."""
    df = pd.read_csv(caminho)
    return int(df.memory_usage(deep=True, index=False).sum()), len(df)


def main():
    if os.path.exists(MANIFESTO) and "--limpar" not in sys.argv:
        print("\033[92m✅ Os dados já estão gerados.\033[0m Nada foi alterado.")
        print("   Para apagar e gerar de novo: make carregar args=--limpar")
        return
    print("Gerando %d dias (%d meses) de clickstream da Liga Sudoers..." % (ev.DIAS, ev.MESES))
    inicio = time.time()
    shutil.rmtree(BRUTO, ignore_errors=True)
    os.makedirs(PASTA)
    cadastro = ev.Cadastro()
    dias, por_mes = [], {}
    for dia in range(ev.DIAS):
        e = ev.eventos_do_dia(dia, cadastro)
        destino = os.path.join(PASTA, ev.data(dia).strftime("%Y-%m-%d") + ".csv")
        csv.write_csv(ev.tabela(dia, e), destino, csv.WriteOptions(quoting_style="none"))
        bytes_mem, linhas = _footprint_do_csv(destino)
        r = dict(ev.resumo(dia, e), bytes_csv=os.path.getsize(destino), bytes_mem=bytes_mem)
        dias.append(r)
        m = r["mes"]
        acc = por_mes.setdefault(m, {"mes": m, "linhas": 0, "bytes_mem": 0, "bytes_csv": 0, "arquivos": 0})
        acc["linhas"] += r["eventos"]; acc["bytes_mem"] += bytes_mem
        acc["bytes_csv"] += r["bytes_csv"]; acc["arquivos"] += 1
        if (dia + 1) % 30 == 0:
            print("  %3d dias · %6.2f milhões de eventos" % (dia + 1, sum(d["eventos"] for d in dias) / 1e6))

    # footprint ACUMULADO por mes (os primeiros N meses juntos): e o que o
    # aluno mede quando carrega "os primeiros N meses" de uma vez.
    volumes, linhas_acc, mem_acc, csv_acc = [], 0, 0, 0
    for m in range(1, ev.MESES + 1):
        linhas_acc += por_mes[m]["linhas"]; mem_acc += por_mes[m]["bytes_mem"]; csv_acc += por_mes[m]["bytes_csv"]
        volumes.append({"meses": m, "linhas": linhas_acc,
                        "memoria_mb": round(mem_acc / 1024 / 1024, 1),
                        "disco_mb": round(csv_acc / 1024 / 1024, 1),
                        "cabe": mem_acc / 1024 / 1024 <= ev.ORCAMENTO_MB})
    total = {k: sum(d[k] for d in dias) for k in ("eventos", "compras") }
    manifesto = {"semente": ev.SEMENTE, "hoje": ev.HOJE.strftime("%Y-%m-%d"),
                 "orcamento_mb": ev.ORCAMENTO_MB, "dias": ev.DIAS, "meses": ev.MESES,
                 "volumes": volumes, "total": total, "por_dia": dias}
    os.makedirs(os.path.dirname(MANIFESTO), exist_ok=True)
    with open(MANIFESTO, "w", encoding="utf-8") as fh:
        json.dump(manifesto, fh, indent=1)
    limite = next((v["meses"] for v in volumes if not v["cabe"]), None)
    print("\033[92m✅ %s eventos, %.0f MB em %d arquivos\033[0m (%.0fs)"
          % (format(total["eventos"], ",d").replace(",", "."), csv_acc / 1024 / 1024, ev.DIAS, time.time() - inicio))
    print("   orçamento: %d MB · o pandas estoura a partir do mês %s"
          % (ev.ORCAMENTO_MB, limite if limite else "— (nunca, aumente o volume)"))


if __name__ == "__main__":
    main()
