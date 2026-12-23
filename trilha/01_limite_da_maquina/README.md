# 1️⃣ O limite da máquina

> ⬅️ [README principal](../../README.md) · Etapa 1 de 4

| | |
|---|---|
| **Notebook** | `notebooks/01_limite_da_maquina.ipynb` |
| **Você constrói** | a medida de onde o pandas para |
| **A prova** | `make conferir e=1` |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

A análise de um mês de cliques rodava liso no notebook. A de seis meses trava.
Antes de trocar de ferramenta ou comprar memória, a pergunta certa é: **onde,
exatamente, o pandas para — e por quê?**

Nesta etapa você mede o **footprint** (a memória que o DataFrame ocupa) de
volumes crescentes, contra um **orçamento** fixo (o limite de memória do
container, que simula o que um notebook de 8 GB tem livre). Como os dados são
determinísticos e o orçamento é o mesmo para todos, **o ponto em que o pandas
para é igual em qualquer máquina** — o que muda de computador para computador é
só a velocidade, não o limite.

> 💡 O `liga.medir` mede com segurança: lê um dia de cada vez e soma, sem nunca
> juntar tudo na memória. Assim a medida nunca trava a sua máquina.

<!-- videos:inicio -->
## 🎬 Vídeos e artigos desta etapa

- [Grandes Dados  O Gargalo da Sua Máquina Explicado](https://www.youtube.com/shorts/fvLcETEyRyE) — corte rápido
- [Aula 03 - Diferenças entre BI e Data Science](https://www.youtube.com/watch?v=hjhMhx9cqEM)
- [Aula 03 - A importância de saber usar os tipos de dados](https://www.youtube.com/watch?v=TOvULYGOGes)
- [Capítulo 3: O Grão, o Dado e a Máquina — A Nova Cadeia Produtiva Digital](https://medium.com/@aquino.vale/cap%C3%ADtulo-3-o-gr%C3%A3o-o-dado-e-a-m%C3%A1quina-a-nova-cadeia-produtiva-digital-8bac3aab6705) — artigo
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra **`01_limite_da_maquina.ipynb`** no JupyterLab.
2. Rode a seção **1.1**: para cada volume (1 a 6 meses), ela mede linhas e MB, e
   diz se **cabe** no orçamento.
3. Na seção **1.2**, veja qual é o primeiro mês que passa do orçamento.
4. A seção **1.3** salva a sua medida em `resultados/01_limite.csv`.

## ✍️ Sua vez

Esta etapa é de **medir e concluir**. Em `resultados/01_resposta.md` (a seção
final do notebook cria o arquivo), escreva, com as suas palavras: **em que mês o
pandas para e por que a medida é a mesma em qualquer máquina.** É uma resposta
que só você grava — a conferência verifica que você respondeu, não corrige o
texto.

## ✔️ Confira a etapa 1

<!-- rodar: shell -->
```bash
make conferir e=1
```

A conferência bate a sua tabela com a referência (linhas, memória e `cabe`),
confirma o mês do limite e checa que você escreveu a sua resposta.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=1` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `memoria_mb não bate` | use `liga.medir(meses)`, que soma `df.memory_usage(deep=True)`; a tolerância é de poucos MB |
| `cabe não bate` | `cabe` é `memoria_mb <= orçamento`; o orçamento está em `liga.orcamento_mb()` |
| `falta resultados/01_resposta.md` | rode a célula da "Sua vez" e escreva a sua resposta (tire o `>`) |

## ✅ Antes de seguir

* [ ] Medi os 6 volumes e vi onde o pandas passa do orçamento
* [ ] Entendi por que o ponto é o mesmo em qualquer máquina
* [ ] `make conferir e=1` termina com **✅ Etapa 1 conferida**

---

# ➡️ Continue em [trilha/02_antes_de_distribuir/README.md](../02_antes_de_distribuir/README.md)
