# -*- coding: utf-8 -*-
"""
Leitura do MOMENTO da Liga para a disciplina de escala.

O universo canonico (500 pessoas, 200 produtos, 6 aneis de fraude, semente 42)
vem IMUTAVEL da familia de imagens, na imagem so-de-dados liga-dados, montada
num volume em /momento. A extensao do clickstream (gerador/eventos.py) so LE
este universo e ACRESCENTA os cliques de seis meses; nunca altera uma linha do
momento. Por isso os numeros do universo (pessoas, aparelhos, aneis) sao os
mesmos deste curso e de todos os outros da Jornada.

    python -m gerador.momento qual       imprime o nome do momento
    python -m gerador.momento conferir    confere que o momento bate (sha256)
"""
import csv
import glob
import hashlib
import json
import os
import sys

MOMENTO = os.getenv("MOMENTO", "v1-padrao-2026-09")


def diretorio_momento(momento=None, raiz_env="LIGA_MOMENTO_DIR"):
    """A pasta do momento (que contem universo/pessoas.csv), na ordem de
    preferencia. O docker-compose monta a imagem liga-dados em /momento."""
    momento = momento or MOMENTO
    candidatos = []
    env = os.getenv(raiz_env)
    if env:
        candidatos += [os.path.join(env, momento), env]
    candidatos += [os.path.join("/momento", momento), os.path.join("/opt/liga/momentos", momento)]
    for d in candidatos:
        if os.path.isdir(d) and os.path.isfile(os.path.join(d, "universo", "pessoas.csv")):
            return d
    for base in ("/momento", "/opt/liga/momentos", env):
        if base and os.path.isdir(base):
            subs = [p for p in glob.glob(os.path.join(base, "*")) if os.path.isdir(p)]
            if len(subs) == 1 and os.path.isfile(os.path.join(subs[0], "universo", "pessoas.csv")):
                return subs[0]
    return None


def _universo_dir(momento=None):
    d = diretorio_momento(momento)
    if not d:
        raise FileNotFoundError(
            "nao encontrei o momento '%s'. Rode: make instalar  "
            "(ou aponte LIGA_MOMENTO_DIR para a pasta com universo/pessoas.csv)" % (momento or MOMENTO))
    return os.path.join(d, "universo")


def _linhas(caminho):
    with open(caminho, encoding="utf-8") as f:
        for campos in csv.reader(f):
            if campos:
                yield campos


class UniversoMomento:
    """O universo canonico lido do momento, no formato que a extensao usa.

    Os CSV do momento sao SEM CABECALHO, na ordem da chave. As colunas vem do
    MOMENTO.json do momento:
      universo/pessoas.csv  : id, nome, sexo, dt_nasc, cpf, email, telefone,
                              uf, cidade, dispositivo_padrao, device_id, created_at
      universo/aneis_fraude.csv         : id_anel, dispositivo, device_id, telefone
      universo/aneis_fraude_membros.csv : id_anel, id_pessoa
      universo/produtos.csv : id, id_categoria, categoria, descricao, valor_unit, ...
    """

    def __init__(self, momento=None):
        u = _universo_dir(momento)
        self.pessoas = [{"id": int(c[0]), "uf": c[7], "dispositivo_padrao": c[9], "device_id": c[10]}
                        for c in _linhas(os.path.join(u, "pessoas.csv"))]
        self.pessoas.sort(key=lambda p: p["id"])
        aneis = {int(c[0]): {"id_anel": int(c[0]), "dispositivo": c[1], "device_id": c[2], "membros": []}
                 for c in _linhas(os.path.join(u, "aneis_fraude.csv"))}
        for c in _linhas(os.path.join(u, "aneis_fraude_membros.csv")):
            aneis[int(c[0])]["membros"].append(int(c[1]))
        for a in aneis.values():
            a["membros"].sort()
        self.aneis_fraude = [aneis[k] for k in sorted(aneis)]
        prods = sorted(((int(c[0]), c[2]) for c in _linhas(os.path.join(u, "produtos.csv"))), key=lambda x: x[0])
        self.produtos = [{"id": pid, "categoria": cat} for pid, cat in prods]


def ler_universo(momento=None):
    """O universo canonico do momento (so leitura)."""
    return UniversoMomento(momento)


# --------------------------------------------------------------------------
# introspeccao: o liga.mk usa 'qual' e 'conferir'
# --------------------------------------------------------------------------
def _sha256(caminho):
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(65536), b""):
            h.update(bloco)
    return h.hexdigest()


def qual():
    print(MOMENTO)
    return 0


def conferir():
    d = diretorio_momento()
    if not d:
        print("X momento '%s' nao encontrado: make instalar" % MOMENTO)
        return 1
    pessoas = os.path.join(d, "universo", "pessoas.csv")
    n = sum(1 for _ in _linhas(pessoas))
    if n != 500:
        print("X o momento tem %d pessoas; o esperado sao 500" % n)
        return 1
    mj = os.path.join(d, "MOMENTO.json")
    if os.path.isfile(mj):
        try:
            meta = json.load(open(mj, encoding="utf-8"))
        except ValueError:
            meta = {}
        esperado = (meta.get("arquivos", {}).get("universo/pessoas.csv", {}) or {}).get("sha256")
        if esperado and _sha256(pessoas) != esperado:
            print("X o universo/pessoas.csv nao bate com o MOMENTO.json (outro momento?)")
            print("   rode: make restaurar-momento")
            return 1
    print("OK momento %s: 500 pessoas, integro" % MOMENTO)
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "qual"
    raise SystemExit({"qual": qual, "conferir": conferir}.get(cmd, qual)())
