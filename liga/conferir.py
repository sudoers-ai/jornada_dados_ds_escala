# -*- coding: utf-8 -*-
"""
A prova de cada etapa. Olha os ARQUIVOS que voce produziu (em resultados/ e
saida/) e compara com a resposta certa, que o repositorio conhece porque os
dados sao deterministicos.

    make conferir e=1        a etapa 1, item por item
    conferir(1)              o mesmo, no notebook

As quatro etapas:
    1  O limite da maquina   resultados/01_limite.csv + resultados/01_resposta.md
    2  Antes de distribuir   saida/atividade.parquet + resultados/02_memoria.csv
    3  O dado que viaja       saida/atividade_spark + resultados/03_shuffle.md
    4  A matriz               resultados/04_matriz.csv + resultados/04_recomendacao.md
"""
import glob
import os
import sys

import pandas as pd

from liga import comum
from liga.comum import A, C, F, N, R, RESULTADOS, SAIDA, V, manifesto, milhar

TITULO = {0: "Ambiente", 1: "O limite da máquina", 2: "Antes de distribuir",
          3: "O dado que viaja", 4: "A matriz"}
ROTEIRO = {0: "README.md", 1: "trilha/01_limite_da_maquina/README.md",
           2: "trilha/02_antes_de_distribuir/README.md", 3: "trilha/03_dado_que_viaja/README.md",
           4: "trilha/04_matriz/README.md"}
ETAPAS_QUE_CONTAM = [1, 2, 3, 4]
TOLERANCIA_MB = 8.0           # as medidas de memoria podem variar alguns MB


# --------------------------------------------------------------------------
# comparar a analise do aluno com a referencia (DuckDB: pouca memoria)
# --------------------------------------------------------------------------
def comparar_atividade(caminho, meses=None):
    """Compara um parquet (arquivo ou pasta) com a atividade de referencia.
    Devolve (linhas_aluno, linhas_ref, so_aluno, so_ref, erradas) em que
    erradas e [(coluna, n, exemplo)]."""
    import duckdb
    meses = meses or manifesto()["meses"]
    arqs = comum.arquivos_dos_meses(meses)
    alvo = os.path.join(caminho, "*.parquet") if os.path.isdir(caminho) else caminho
    con = duckdb.connect()
    con.execute("SET threads=2")
    con.execute("CREATE TABLE ref AS SELECT id_pessoa, CAST(ts AS DATE) AS dia, "
                "count(*) AS eventos, count(DISTINCT id_sessao) AS sessoes, "
                "count(DISTINCT device_id) AS aparelhos, sum(duracao_ms) AS duracao_ms, "
                "count(*) FILTER (WHERE tipo_evento='compra') AS compras "
                "FROM read_csv(?, header=true) GROUP BY 1,2", [arqs])
    con.execute("CREATE TABLE aluno AS SELECT id_pessoa::BIGINT AS id_pessoa, CAST(dia AS DATE) AS dia, "
                "eventos::BIGINT AS eventos, sessoes::BIGINT AS sessoes, aparelhos::BIGINT AS aparelhos, "
                "duracao_ms::BIGINT AS duracao_ms, compras::BIGINT AS compras FROM read_parquet(?)", [alvo])
    n_al = con.execute("SELECT count(*) FROM aluno").fetchone()[0]
    n_ref = con.execute("SELECT count(*) FROM ref").fetchone()[0]
    so_al = con.execute("SELECT count(*) FROM (SELECT id_pessoa,dia FROM aluno EXCEPT SELECT id_pessoa,dia FROM ref)").fetchone()[0]
    so_ref = con.execute("SELECT count(*) FROM (SELECT id_pessoa,dia FROM ref EXCEPT SELECT id_pessoa,dia FROM aluno)").fetchone()[0]
    erradas = []
    for col in ("eventos", "sessoes", "aparelhos", "duracao_ms", "compras"):
        n = con.execute("SELECT count(*) FROM aluno a JOIN ref r USING (id_pessoa, dia) "
                        "WHERE a.%s IS DISTINCT FROM r.%s" % (col, col)).fetchone()[0]
        if n:
            ex = con.execute("SELECT a.id_pessoa, a.dia, a.%s, r.%s FROM aluno a JOIN ref r USING (id_pessoa,dia) "
                             "WHERE a.%s IS DISTINCT FROM r.%s ORDER BY 1,2 LIMIT 1" % (col, col, col, col)).fetchone()
            erradas.append((col, n, ex))
    return n_al, n_ref, so_al, so_ref, erradas


# --------------------------------------------------------------------------
def _ler_csv(caminho):
    return pd.read_csv(caminho) if os.path.isfile(caminho) else None


def _texto_preenchido(caminho):
    """True se o arquivo existe e tem alguma frase (a 'Sua vez' do aluno)."""
    if not os.path.isfile(caminho):
        return False
    linhas = [l.strip() for l in open(caminho, encoding="utf-8").read().splitlines()
              if l.strip() and not l.strip().startswith("#") and not l.strip().startswith(">")]
    return sum(len(l) for l in linhas) >= 20


def examinar(n):
    """Confere a etapa n e devolve (linhas_do_relatorio, pendencias)."""
    saida, pend = [], []

    def ok(t):
        saida.append("  %s✅%s %s" % (V, F, t))

    def erro(t, *det):
        pend.append(t)
        saida.append("  %s❌%s %s" % (R, F, t))
        for d in det:
            saida.append("       %s" % d)

    def nota(*linhas):
        for l in linhas:
            saida.append("  %s%s%s" % (C, l, F))

    m = manifesto()
    if m is None:
        erro("os dados ainda não foram gerados (make subir, ou make carregar)")
        return saida, pend

    if n == 1:
        _etapa1(m, ok, erro, nota)
    elif n == 2:
        _etapa2(m, ok, erro, nota)
    elif n == 3:
        _etapa3(m, ok, erro, nota)
    elif n == 4:
        _etapa4(m, ok, erro, nota)
    return saida, pend


def _etapa1(m, ok, erro, nota):
    orc = m["orcamento_mb"]
    df = _ler_csv(os.path.join(RESULTADOS, "01_limite.csv"))
    if df is None:
        erro("falta resultados/01_limite.csv (etapa 1: meça cada volume com liga.medir e grave a tabela)")
    else:
        faltam = [c for c in ("meses", "linhas", "memoria_mb", "cabe") if c not in df.columns]
        if faltam:
            erro("resultados/01_limite.csv sem a(s) coluna(s): %s" % ", ".join(faltam))
        elif sorted(df["meses"].tolist()) != list(range(1, m["meses"] + 1)):
            erro("resultados/01_limite.csv precisa de uma linha por volume (meses de 1 a %d)" % m["meses"])
        else:
            ref = {v["meses"]: v for v in m["volumes"]}
            err_lin = err_mem = err_cabe = 0
            for _, r in df.iterrows():
                v = ref[int(r["meses"])]
                if int(r["linhas"]) != v["linhas"]:
                    err_lin += 1
                if abs(float(r["memoria_mb"]) - v["memoria_mb"]) > TOLERANCIA_MB:
                    err_mem += 1
                if bool(r["cabe"]) != v["cabe"]:
                    err_cabe += 1
            if err_lin:
                erro("a coluna linhas não bate em %d volume(s): conte com liga.medir(meses)" % err_lin)
            if err_mem:
                erro("a coluna memoria_mb não bate em %d volume(s) (tolerância ±%.0f MB): "
                     "use liga.medir(meses), que soma df.memory_usage(deep=True)" % (err_mem, TOLERANCIA_MB))
            if err_cabe:
                erro("a coluna cabe não bate em %d volume(s): cabe = memoria_mb <= orçamento (%d MB)" % (err_cabe, orc))
            if not (err_lin or err_mem or err_cabe):
                limite = next((v["meses"] for v in m["volumes"] if not v["cabe"]), None)
                ok("os %d volumes medidos batem com a referência (linhas, memória e cabe)" % m["meses"])
                ok("o pandas estoura o orçamento de %d MB a partir do mês %s" % (orc, limite))
    if not _texto_preenchido(os.path.join(RESULTADOS, "01_resposta.md")):
        erro("falta a sua resposta em resultados/01_resposta.md",
             "(Sua vez: em que mês o pandas para, e por que a medida é a mesma em qualquer máquina?)")
    else:
        ok("resultados/01_resposta.md respondido (Sua vez)")


def _etapa2(m, ok, erro, nota):
    orc = m["orcamento_mb"]
    parq = os.path.join(SAIDA, "atividade.parquet")
    if not os.path.exists(parq):
        erro("falta saida/atividade.parquet (etapa 2: a análise dos 6 meses, agora que ela cabe)")
    else:
        n_al, n_ref, so_al, so_ref, erradas = comparar_atividade(parq, m["meses"])
        if n_al == n_ref and not so_al and not so_ref and not erradas:
            ok("saida/atividade.parquet bate com a referência: %s linhas (cliente × dia)" % milhar(n_al))
        else:
            if so_ref:
                erro("faltam %s linhas (cliente × dia) que deveriam estar" % milhar(so_ref))
            if so_al:
                erro("sobram %s linhas (cliente × dia) que não deveriam estar" % milhar(so_al))
            if n_al != n_ref and not so_al and not so_ref:
                erro("são %s linhas, esperado %s" % (milhar(n_al), milhar(n_ref)))
            for col, nn, ex in erradas:
                erro("%s: %s linhas diferentes da referência" % (col, milhar(nn)),
                     "exemplo: id_pessoa=%s, dia=%s → seu: %s, esperado: %s" % (ex[0], ex[1], ex[2], ex[3]))
    df = _ler_csv(os.path.join(RESULTADOS, "02_memoria.csv"))
    if df is None:
        erro("falta resultados/02_memoria.csv (a memória do jeito cru e do jeito colunar, nos 6 meses)")
    elif not {"metrica", "memoria_mb"}.issubset(df.columns):
        erro("resultados/02_memoria.csv precisa das colunas metrica e memoria_mb")
    else:
        linha = {str(r["metrica"]).strip().lower(): float(r["memoria_mb"]) for _, r in df.iterrows()}
        cru_ref = m["volumes"][-1]["memoria_mb"]
        if "cru" not in linha or "colunar" not in linha:
            erro("resultados/02_memoria.csv precisa de uma linha metrica=cru e outra metrica=colunar")
        elif abs(linha["cru"] - cru_ref) > TOLERANCIA_MB:
            erro("metrica=cru deveria ser ~%.0f MB (os 6 meses do jeito ingênuo)" % cru_ref)
        elif linha["colunar"] > orc:
            erro("metrica=colunar (%.0f MB) ainda não cabe no orçamento de %d MB: "
                 "pegue só as colunas usadas e use category/tipos" % (linha["colunar"], orc))
        elif linha["colunar"] >= linha["cru"]:
            erro("metrica=colunar deveria ser MENOR que cru: a análise tem que encolher")
        else:
            ok("memória: de %.0f MB (cru) para %.0f MB (colunar), dentro do orçamento de %d MB"
               % (linha["cru"], linha["colunar"], orc))


def _etapa3(m, ok, erro, nota):
    saida_spark = os.path.join(SAIDA, "atividade_spark")
    tem = os.path.isdir(saida_spark) and glob.glob(os.path.join(saida_spark, "*.parquet"))
    if not tem:
        erro("falta saida/atividade_spark (etapa 3: a mesma análise, rodada no Spark)")
    else:
        n_al, n_ref, so_al, so_ref, erradas = comparar_atividade(saida_spark, m["meses"])
        if n_al == n_ref and not so_al and not so_ref and not erradas:
            ok("saida/atividade_spark bate com a referência: %s linhas, igual ao resultado local" % milhar(n_al))
        else:
            if so_ref or so_al:
                erro("o resultado do Spark não tem as mesmas linhas da referência "
                     "(faltam %s, sobram %s)" % (milhar(so_ref), milhar(so_al)))
            for col, nn, ex in erradas:
                erro("%s: %s linhas diferentes da referência" % (col, milhar(nn)),
                     "exemplo: id_pessoa=%s, dia=%s → seu: %s, esperado: %s" % (ex[0], ex[1], ex[2], ex[3]))
    if not _texto_preenchido(os.path.join(RESULTADOS, "03_shuffle.md")):
        erro("falta a sua resposta em resultados/03_shuffle.md",
             "(Sua vez: onde está o shuffle no plano, e por que ele é o passo caro?)")
    else:
        ok("resultados/03_shuffle.md respondido (Sua vez)")


def _etapa4(m, ok, erro, nota):
    df = _ler_csv(os.path.join(RESULTADOS, "04_matriz.csv"))
    alternativas_esp = {"pandas_cru", "pandas_colunar", "duckdb", "spark"}
    if df is None:
        erro("falta resultados/04_matriz.csv (a matriz: uma linha por alternativa)")
    elif "alternativa" not in df.columns or "cabe_no_orcamento" not in df.columns:
        erro("resultados/04_matriz.csv precisa das colunas alternativa e cabe_no_orcamento "
             "(e as suas medidas de cada etapa)")
    else:
        tem = {str(a).strip().lower() for a in df["alternativa"].tolist()}
        falta = alternativas_esp - tem
        if falta:
            erro("a matriz precisa de uma linha para cada alternativa; falta(m): %s" % ", ".join(sorted(falta)))
        else:
            linha = {str(r["alternativa"]).strip().lower(): r for _, r in df.iterrows()}
            def _cabe(a):
                return str(linha[a]["cabe_no_orcamento"]).strip().lower() in ("true", "1", "sim", "verdadeiro")
            if _cabe("pandas_cru"):
                erro("na matriz, pandas_cru NÃO cabe no orçamento (foi o que a etapa 1 mostrou)")
            elif not _cabe("pandas_colunar"):
                erro("na matriz, pandas_colunar cabe no orçamento (foi o que a etapa 2 mostrou)")
            else:
                ok("a matriz tem as 4 alternativas, com o 'cabe no orçamento' coerente com as suas medidas")
    if not _texto_preenchido(os.path.join(RESULTADOS, "04_recomendacao.md")):
        erro("falta a sua recomendação em resultados/04_recomendacao.md",
             "(Sua vez: qual alternativa para o workload da Liga, usando as medidas, e qual o limite dela?)")
    else:
        ok("resultados/04_recomendacao.md respondido (Sua vez)")


# --------------------------------------------------------------------------
def conferir(n=None):
    conferiu(n, silencioso=False)


def conferiu(n=None, silencioso=True):
    if n in (None, "", "todas"):
        return all(conferiu(e, silencioso) for e in ETAPAS_QUE_CONTAM)
    n = int(n)
    saida, pend = examinar(n)
    if not silencioso:
        print()
        print("%sConferindo a etapa %d - %s%s (%s)" % (N, n, TITULO.get(n, "?"), F, ROTEIRO.get(n, "")))
        print()
        print("\n".join(saida))
        print()
        if pend:
            print("%s❌ %d item(ns) a corrigir em %s.%s O texto de cada ❌ diz o que fazer."
                  % (R, len(pend), TITULO.get(n), F))
            print("%s   🧭 Travou? Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve.\n"
                  "   Leia o «Se deu errado» da etapa, rode make conferir e=%d para ver o que falta e peça ajuda na Recepção da Liga (o grupo em que você entra pelo link que o Cogno te envia\n"
                  "   no privado ao entrar na Liga): cole essa saída e marque o Oráculo.\n"
                  "   Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.%s"
                  % (C, n, F))
        else:
            print("%s✅ Etapa %d conferida.%s" % (V, n, F))
        print()
    return not pend


def main():
    n = sys.argv[1] if len(sys.argv) > 1 else "todas"
    return 0 if conferiu(n, silencioso=False) else 1


if __name__ == "__main__":
    raise SystemExit(main())
