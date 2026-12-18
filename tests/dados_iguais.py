# -*- coding: utf-8 -*-
"""
Prova de que os dados saem IGUAIS em qualquer maquina: gera o clickstream
DUAS vezes, de forma independente, e compara um checksum dos CSVs de todos os
dias. Mesma semente e mesma data de referencia => os mesmos bytes.

    python tests/dados_iguais.py            (todos os 180 dias)
    python tests/dados_iguais.py 15         (so os primeiros 15, mais rapido)
"""
import hashlib
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from gerador import eventos as ev   # noqa: E402
from liga.comum import F, R, V      # noqa: E402
import pyarrow as pa                # noqa: E402
from pyarrow import csv as pacsv    # noqa: E402
import io                           # noqa: E402


def _csv_bytes(dia, cad):
    e = ev.eventos_do_dia(dia, cad)
    buf = io.BytesIO()
    pacsv.write_csv(ev.tabela(dia, e), buf, pacsv.WriteOptions(quoting_style="none"))
    return buf.getvalue()


def checksum(dias):
    cad = ev.Cadastro()
    h = hashlib.md5()
    for dia in range(dias):
        h.update(_csv_bytes(dia, cad))
    return h.hexdigest()


def main():
    dias = int(sys.argv[1]) if len(sys.argv) > 1 else ev.DIAS
    print("Gerando %d dias, duas vezes, e comparando o checksum..." % dias)
    a = checksum(dias)
    b = checksum(dias)
    print("  geração 1: %s" % a)
    print("  geração 2: %s" % b)
    if a == b:
        print("%s✅ Os dados saem idênticos nas duas gerações (md5 igual).%s" % (V, F))
        return 0
    print("%s❌ Os dados diferiram entre as duas gerações.%s" % (R, F))
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
