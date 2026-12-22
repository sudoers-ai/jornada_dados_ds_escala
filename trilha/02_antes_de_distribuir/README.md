# 2️⃣ Antes de distribuir

> ⬅️ Anterior: [1. O limite da máquina](../01_limite_da_maquina/README.md) · [README principal](../../README.md) · Etapa 2 de 4

| | |
|---|---|
| **Notebook** | `notebooks/02_antes_de_distribuir.ipynb` |
| **Você constrói** | `saida/atividade.parquet` (a análise que agora cabe) |
| **A prova** | `make conferir e=2` |
| **Tempo** | 50 minutos |

## 🎯 Por que esta etapa existe

A etapa 1 mostrou que os seis meses não cabem **do jeito ingênuo**. Mas, antes
de distribuir, quase sempre dá para fazer caber na mesma máquina, com três
técnicas:

| Técnica | Por quê |
|---|---|
| **Só as colunas usadas** | não leia o que a análise não vai usar |
| **Os tipos certos** | texto que se repete vira `category`; data vira data |
| **Formato colunar (parquet)** | leitura seletiva e arquivos pequenos |

Com isso, a mesma análise — a **atividade diária por cliente** (eventos,
sessões, aparelhos, tempo, compras) — volta a caber no orçamento, e dá
**exatamente o mesmo resultado**.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Engenheiro de Dados  Tudo sobre Tipagem de Dados](https://www.youtube.com/shorts/pyyE-6BX-rw) — corte rápido
- [Aula 02 - Tipos de Dados](https://www.youtube.com/watch?v=vr0Ku2Bzgqg)
- [Aula 12 - Formatos de Arquivos (Hudi, Delta, Iceberg)](https://www.youtube.com/watch?v=uqm6x2mjJuA)
- [Aula 11 - Delta parquet](https://www.youtube.com/watch?v=oZlhQDpP2o0)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra **`02_antes_de_distribuir.ipynb`**.
2. Seção **2.1**: compare a memória do jeito cru e do jeito enxuto, nos 6 meses.
   Ela salva `resultados/02_memoria.csv`.
3. Seção **2.2**: carregue os 6 meses de forma enxuta (`carregar_colunar`) e
   calcule a atividade (`atividade_pandas`). Repare que agora **cabe**.
4. Seção **2.3**: salve em `saida/atividade.parquet`.

## ✔️ Confira a etapa 2

<!-- rodar: shell -->
```bash
make conferir e=2
```

A conferência compara `saida/atividade.parquet` com a referência, linha a
linha, e checa que a memória enxuta cabe no orçamento e é menor que a crua.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=2` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `metrica=colunar ainda não cabe` | pegue só as colunas usadas e use `category` no texto que se repete |
| `linhas diferentes da referência` | a conferência diz a coluna e um exemplo; o grão é 1 linha por cliente × dia |
| `falta saida/atividade.parquet` | rode a seção 2.3 |

## ✅ Antes de seguir

* [ ] Vi a memória cair do jeito cru para o jeito colunar
* [ ] A análise dos 6 meses coube e deu o mesmo resultado
* [ ] `make conferir e=2` termina com **✅ Etapa 2 conferida**

---

# ➡️ Continue em [trilha/03_dado_que_viaja/README.md](../03_dado_que_viaja/README.md)
