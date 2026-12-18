# 🚨 Os chamados do dia a dia: como são feitos

> ⬅️ [README principal](../README.md)

Para quem mantém o repositório. O aluno usa só os comandos do README.

## Um chamado é uma pasta

| Arquivo | O que é |
|---|---|
| `chamado.md` | o pedido: `# Título`, `**De:** quem pediu`, o que é "resolvido" |
| `dica1.md` a `dica3.md` | onde olhar, o que está errado, como resolver |
| `problema.py` | o script com o defeito. O `make cenario` copia para `chamados/<c>.py`. Ele define `resolver()` |
| `conferir.py` | define `checar(resolver) -> [(ok, texto)]`: a prova |

O motor fica em `liga/cenarios.py`; o estado do aluno, em `.cenarios.json` e na
pasta `chamados/`, os dois fora do git. A conferência roda o `resolver()` do
aluno e compara com a resposta certa, que o repositório calcula com DuckDB sobre
os CSVs determinísticos.

## Os níveis

* **🟢 Júnior:** o pedido diz o que está errado e onde olhar. A conferência aponta o problema.
* **🟡 Pleno:** o pedido traz só o sintoma; a causa fica escondida. A conferência conta o que
  não bate e dá um exemplo, sem dizer qual linha.
* **🔴 Sênior:** o pedido diz o que precisa acontecer, e o como é decisão do aluno. A
  conferência roda o trabalho dele em vários casos.

## As regras

* **Nenhum atalho resolve.** O defeito está no `resolver()` do chamado; nem `make gabarito`
  (da trilha) nem `make carregar` o consertam.
* **Só vale com o chamado aberto:** sem o `make cenario`, o `make conferir c=` reprova.
* **A última linha diz o que falta**, em português: é ela que a Jornada mostra.
* **O repositório não sabe de tokens.** O relógio, o preço das dicas e os tokens de conhecimento são da Jornada.
* **Sem solução aqui:** o repositório é público. As soluções ficam num lugar privado.

## Estado em 18/12/2026

* 🟢 Júnior (j1, j2, j3): **prontos** (entrega 1).
* 🟡 Pleno (p1, p2, p3): **prontos** (entrega 2). Temas: *shuffle* e distinto que não soma
  entre pedaços (p1), borda de partição (p2) e amostra × total exato (p3).
* 🔴 Sênior (s1, s2, s3): **prontos** (entrega 2). Temas: a decisão de distribuir (s1),
  chave quente / *skew* (s2) e processamento incremental × recálculo do zero (s3).

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e aplica PASTA/<c>.py (a certa) e confere que passa
```

Se a pasta também tiver soluções erradas, com o nome `<c>.errada*.py`
(`j1.errada1.py`...), o teste aplica cada uma antes da certa e confere que a
conferência **reprova**: é a prova de que meia solução não fecha o chamado.
