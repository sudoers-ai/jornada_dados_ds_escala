# 4️⃣ A matriz

> ⬅️ Anterior: [3. O dado que viaja](../03_dado_que_viaja/README.md) · [README principal](../../README.md) · Etapa 4 de 4

| | |
|---|---|
| **Notebook** | `notebooks/04_matriz.ipynb` |
| **Você constrói** | a matriz e a recomendação para o workload da Liga |
| **A prova** | `make conferir e=4` |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

Você mediu três coisas: o limite do pandas cru (etapa 1), o ganho de enxugar
(etapa 2) e o Spark distribuído (etapa 3). Esta etapa é a **decisão**: juntar
tudo numa **matriz de alternativas** e recomendar um caminho para o workload da
Liga — seis meses de cliques, a atividade diária recalculada numa máquina.

A regra de ouro da disciplina: **distribuir é uma decisão de volume e de custo,
não o ponto de partida.** A matriz existe para a recomendação se apoiar nas suas
medidas, e para registrar o **limite** da escolha (quando ela deixaria de valer).

Batch e streaming entram aqui só como **teoria**: na matriz, o Spark representa
o processamento em lote que escala; processar em fluxo contínuo (streaming) é a
disciplina de engenharia de dados, e aparece como uma coluna de "quando a
decisão de negócio pede atualização contínua".

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Processamento Distribuído  A Nova Locomotiva da Humanidade](https://www.youtube.com/shorts/o0Tqy5DgRT0) — corte rápido
- [Aula 17 -  Data Lake vs  DW vs Lake House](https://www.youtube.com/watch?v=fypYvwFgwNQ)
- [Aula 13 - Streaming](https://www.youtube.com/watch?v=gnHJrsGMIQc)
- [Aula 18 -  Ferramentas para Realtime](https://www.youtube.com/watch?v=PHh2s2NsfoQ)
- [Mitos e verdades no mundo dos dados](https://www.youtube.com/watch?v=z9XmbYXEZR8)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra **`04_matriz.ipynb`**.
2. Seção **4.1**: monte a matriz com as suas medidas (pandas cru, pandas
   colunar, DuckDB, Spark) e o "cabe no orçamento" de cada uma. Ela salva
   `resultados/04_matriz.csv`.

## ✍️ Sua vez

Em `resultados/04_recomendacao.md`, escreva **qual alternativa você recomenda
para o workload da Liga, usando as medidas, e qual é o limite dessa escolha**
(a partir de que ponto o Spark passaria a compensar). É a sua decisão de
projeto — a conferência verifica que você a registrou.

## ✔️ Confira a etapa 4

<!-- rodar: shell -->
```bash
make conferir e=4
```

A conferência checa que a matriz tem as quatro alternativas, que o "cabe no
orçamento" é coerente com as suas medidas (pandas cru não cabe, pandas colunar
cabe) e que você escreveu a recomendação.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=4` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `falta uma linha para cada alternativa` | a matriz precisa de `pandas_cru`, `pandas_colunar`, `duckdb` e `spark` |
| `pandas_cru NÃO cabe no orçamento` | corrija o `cabe_no_orcamento` com a medida da etapa 1 |
| `falta resultados/04_recomendacao.md` | rode a célula da "Sua vez" e escreva a recomendação |

## ✅ Antes de seguir

* [ ] Montei a matriz com as minhas medidas
* [ ] Recomendei um caminho e registrei o limite dele
* [ ] `make conferir e=4` termina com **✅ Etapa 4 conferida**

---

# 🏁 Trilha completa

Siga para os **chamados do dia a dia**: `make cenarios`. E veja o seu placar com
`make progresso`.
