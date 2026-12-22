# 3️⃣ O dado que viaja

> ⬅️ Anterior: [2. Antes de distribuir](../02_antes_de_distribuir/README.md) · [README principal](../../README.md) · Etapa 3 de 4

| | |
|---|---|
| **Notebook** | `notebooks/03_dado_que_viaja.ipynb` |
| **Você constrói** | `saida/atividade_spark` (a mesma análise, no Spark) |
| **A prova** | `make conferir e=3` |
| **Tempo** | 50 minutos |

## 🎯 Por que esta etapa existe

Quando os dados não cabem numa máquina, distribui-se: vários executores
processam pedaços em paralelo. Aqui você roda a mesma análise no **Spark** (em
modo local, dentro do container) e vê o que ele faz por baixo — em especial o
**shuffle**, o passo em que os dados viajam entre os executores. É o passo caro,
e saber enxergá-lo no plano é o que separa "rodou" de "rodou bem".

O resultado tem que ser **igual** ao do pandas da etapa 2: a conta é a mesma; o
que muda é a forma de executá-la.

> ⚠️ O Spark sobe um processo Java dentro do container. A primeira célula leva
> alguns segundos.

<!-- videos:inicio -->
## 🎬 Vídeos e artigos desta etapa

- [Engenharia de Dados  Domine o Armazenamento Distribuído!](https://www.youtube.com/shorts/Mih933R15Qc) — corte rápido
- [03 - Ecossistema Hadoop - Sudoers](https://www.youtube.com/watch?v=POWd8nSVXt0)
- [02 - DataLake - Sudoers](https://www.youtube.com/watch?v=QnKoXtrKfgs)
- [Um pouco sobre processamento massivo paralelo](https://medium.com/@aquino.vale/um-pouco-sobre-processamento-massivo-paralelo-5111ea82dfce) — artigo
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra **`03_dado_que_viaja.ipynb`**.
2. Seção **3.1 e 3.2**: suba a sessão Spark, leia os CSVs com o esquema e monte
   a agregação.
3. Seção **3.3**: rode `atividade.explain("formatted")` e **ache o `Exchange`**
   no plano — é o shuffle.
4. Seção **3.4**: grave em `saida/atividade_spark`.

A interface do Spark fica em **http://localhost:9162** (a porta do `.env`) enquanto a
sessão está de pé.

## ✍️ Sua vez

Em `resultados/03_shuffle.md`, escreva **onde está o shuffle no plano e por que
ele é o passo caro**. É a sua leitura do plano — a conferência verifica que você
respondeu.

## ✔️ Confira a etapa 3

<!-- rodar: shell -->
```bash
make conferir e=3
```

A conferência compara `saida/atividade_spark` com a referência (tem que ser
igual ao resultado local) e checa a sua resposta sobre o shuffle.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=3` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `falta saida/atividade_spark` | rode a seção 3.4 (`.write.parquet`) |
| o resultado difere do local | confira o esquema e a agregação (a mesma da etapa 2) |
| a sessão Spark não sobe | `make status`; se precisar, `make consertar` |

## ✅ Antes de seguir

* [ ] Rodei a análise no Spark e achei o shuffle no plano
* [ ] O resultado do Spark é igual ao do pandas
* [ ] `make conferir e=3` termina com **✅ Etapa 3 conferida**

---

# ➡️ Continue em [trilha/04_matriz/README.md](../04_matriz/README.md)
