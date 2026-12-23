# 📈 Liga Sudoers — Advanced Analytics em Escala
> 🗺️ **Na Jornada, este curso é «A análise que travou o computador».** Você mede, em vez de chutar: onde o pandas para, quanto dá para enxugar, o que o Spark muda, e recomenda um caminho com números.
> Veja onde ele fica no [Mapa da Jornada](https://sudoers-ai.github.io/#/mapa/jornada_dados_ds_escala) e [como a Jornada funciona](https://sudoers-ai.github.io/#/como).

> Parte da **Jornada de Dados**, Mapa do Cientista de Dados. Esta disciplina é
> sobre **decidir quando distribuir** — e, antes disso, descobrir que na maior
> parte das vezes não é preciso.
>
> Este repositório é **autocontido**: não depende de nenhum outro. Você só
> precisa de Docker e `make`.

A análise de **seis meses de cliques** da Liga Sudoers trava o notebook do
analista. Comprar memória? Trocar de ferramenta? Mudar a pergunta? Em vez de
chutar, você vai **medir** — onde o pandas para, quanto dá para enxugar, o que o
Spark muda — e, no fim, montar uma **matriz** e recomendar um caminho, com
números.

---

## 🎯 O que você vai aprender

Não é "como escrever um job Spark" (isso é engenharia de dados). É **quando** um
workload analítico precisa sair de uma máquina — e como provar isso com medidas.

| Conceito | A pergunta que ele responde |
|---|---|
| **Limite de memória** | "A partir de que volume o pandas para?" |
| **Footprint e tipos** | "Por que o mesmo dado ocupa 5x mais como texto?" |
| **Formato colunar** | "Como ler só o que preciso?" |
| **Processamento distribuído** | "O que o Spark faz por baixo?" |
| **Shuffle** | "Qual é o passo caro, e por quê?" |
| **Matriz de decisão** | "Distribuir compensa para este workload?" |

---

## 🧭 Como a disciplina funciona

```
  VOCÊ MEDE / DECIDE         O REPOSITÓRIO CONFERE          VOCÊ VÊ O EFEITO
┌─────────────────┐       ┌───────────────────────────┐   ┌──────────────────────┐
│ notebook no      │       │ make conferir e=N         │   │ a mesma análise      │
│ JupyterLab       │ ────► │                           │ ─►│ cabendo, ou          │
│ (pandas/DuckDB/  │       │ ✅ bate com a referência  │   │ distribuída no Spark │
│  Spark)          │       │ ❌ diz o que ainda falta  │   │                      │
└─────────────────┘       └───────────────────────────┘   └──────────────────────┘
```

1. **Cada etapa é um notebook guiado.** Você mede, constrói ou decide, e salva o
   resultado em `resultados/` ou `saida/`.
2. **Toda etapa termina com uma prova.** A conferência compara o que você
   produziu com a resposta certa, que o repositório conhece porque os dados são
   determinísticos.
3. **As etapas de decisão têm "Sua vez":** uma resposta que só você grava.
4. **Dois comandos dizem onde você está.** `make status` e `make conferir e=N`.
5. 🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=N` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

---

## ✅ Pré-requisitos

* [ ] **Docker** e **Docker Compose v2**
* [ ] **`make`**
* [ ] ~3 GB de RAM livres e ~3 GB de disco (a imagem da Jornada tem ~2,3 GB)
* [ ] Um navegador (o JupyterLab abre nele)

> **Você não precisa instalar Python, Jupyter, pandas, DuckDB nem Spark.** Tudo
> roda dentro de um container. O Spark roda em **modo local**, sem cluster.

### 🪟 Estou no Windows (a maioria da turma)

Siga primeiro o guia **[Preparando o Windows](./docs/windows.md)** (WSL2, Docker
Desktop e `make`, cerca de 20 minutos). Depois, continue do passo
[3. Confira o terreno](#3-confira-o-terreno).

> ⚠️ No Windows, **os comandos da trilha são digitados no terminal do Ubuntu
> (WSL)**, nunca no PowerShell. O JupyterLab você abre no navegador do Windows.

### 🐧 Estou no Linux ou no Mac

Além do Docker, falta só o `make`: `sudo apt install make` (Ubuntu/Debian),
`sudo dnf install make` (Fedora) ou `xcode-select --install` (Mac).

---

## ▶️ Começando em 5 minutos

### 1. Baixe o repositório

Digite uma linha de cada vez:

```bash
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/jornada_dados_ds_escala.git
cd jornada_dados_ds_escala
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

Já baixou em outra pasta e ainda não clicou em **Instalar**? No terminal, crie a pasta com `mkdir -p ~/jornada`, mova o curso com `mv ~/jornada_dados_ds_escala ~/jornada/` (se você baixou em outro lugar, troque `~/jornada_dados_ds_escala` por ele) e recarregue a página. Se já clicou, peça ajuda na Recepção da Liga antes de mover.

### 2. Confira se você tem o `make`

```bash
make --version
```

### 3. Confira o terreno

```bash
make verificar
```

### 4. Baixe as ferramentas da Jornada

```bash
make instalar
```

Baixa as imagens prontas da Jornada (Python, JupyterLab, Spark e o universo da
Liga), travadas em `liga.versao`. Só na primeira vez; depois ficam guardadas no
seu computador. Você não instala Python, pandas, DuckDB nem Spark na máquina.

> Se um dia aparecer "há versão nova", é porque a Jornada melhorou as
> ferramentas. Enquanto você estiver no meio de um chamado, nada muda. Quando
> quiser atualizar, feche os chamados abertos e rode `make atualizar`.

### 5. Suba o ambiente

```bash
make subir
```

Sobe o JupyterLab e, na primeira vez, **gera o clickstream** determinístico
(seis meses, um arquivo por dia) a partir do universo da Liga. No fim, mostra o
endereço do JupyterLab e o orçamento de memória da disciplina.

### 6. Abra o JupyterLab

No navegador: **http://localhost:9161**. Abre na pasta `notebooks`, com os
quatro notebooks da trilha. Não pede senha.

### 7. Veja onde você está

```bash
make status
```

### 8. Confira o ambiente (etapa 0)

```bash
make conferir e=0
```

---

## 🗺️ A trilha

Cada etapa tem um **roteiro** (README da pasta `trilha/`) e um **notebook**.
Leia o roteiro, depois abra o notebook. Siga na ordem.

| # | Etapa | Notebook | Você faz | A prova |
|---|---|---|---|---|
| 1 | [O limite da máquina](./trilha/01_limite_da_maquina/README.md) | `01_limite_da_maquina` | mede onde o pandas para | `make conferir e=1` |
| 2 | [Antes de distribuir](./trilha/02_antes_de_distribuir/README.md) | `02_antes_de_distribuir` | faz a análise caber de novo | `make conferir e=2` |
| 3 | [O dado que viaja](./trilha/03_dado_que_viaja/README.md) | `03_dado_que_viaja` | roda no Spark e lê o plano | `make conferir e=3` |
| 4 | [A matriz](./trilha/04_matriz/README.md) | `04_matriz` | compara e recomenda | `make conferir e=4` |

Tempo estimado: de 3 a 4 horas. É a disciplina mais **teórica** do mapa: o foco
é decidir, não construir o job. O ambiente guarda o seu progresso entre uma aula
e outra.

---

## 🧭 Onde eu parei? Fiz certo?

Dois comandos acompanham você pela trilha. Eles olham o **estado** (os dados e os
arquivos que você produziu), e não o que você digitou, e não mexem no seu
trabalho.

```bash
make status          # onde eu parei?  o serviço e o resumo de cada etapa
make conferir e=2    # fiz certo?      uma etapa, item por item
```

| Símbolo | Quer dizer |
|---|---|
| ✅ | está feito e está certo |
| ❌ | falta fazer, ou ficou diferente do esperado (o texto diz o que resolve) |

O que cada conferência olha:

| Comando | O que é conferido |
|---|---|
| `make conferir e=0` | o JupyterLab responde, o clickstream foi gerado, os notebooks estão na pasta |
| `make conferir e=1` | `resultados/01_limite.csv` bate com a referência, e a sua resposta foi escrita |
| `make conferir e=2` | `saida/atividade.parquet` bate com a referência, e a memória enxuta cabe |
| `make conferir e=3` | `saida/atividade_spark` é igual ao resultado local, e a sua resposta foi escrita |
| `make conferir e=4` | a matriz tem as alternativas coerentes com as medidas, e a recomendação foi escrita |

---

## 🚨 Chamados do dia a dia

Depois da trilha, vem o trabalho de verdade: alguém da Liga abre um chamado, e o
problema aparece **no seu ambiente**. São 9 chamados: 🟢 Júnior (`j1` a `j3`),
🟡 Pleno (`p1` a `p3`) e 🔴 Sênior (`s1` a `s3`).

| Comando | O que faz |
|---|---|
| `make cenarios` | lista os chamados: abertos, resolvidos e as dicas vistas |
| `make cenario c=j1` | abre o chamado `j1`: copia o script com o problema e mostra o pedido |
| `make dica c=j1` | a próxima dica (são 3) |
| `make conferir c=j1` | resolveu? sem estragar o resto? |
| `make cenario c=0` | desfaz os chamados abertos (os seus arquivos ficam) |

Cada chamado entrega um arquivo `chamados/<c>.py` com uma função `resolver()`
que você corrige. O problema está sempre no `resolver()`: mexer nos dados não
resolve.

> Quem é da Liga Sudoers abre os chamados pela **Jornada**, na tela **Meu
> trabalho**, onde cada chamado tem relógio e vale tokens de conhecimento da Liga.

Para quem mantém o repositório: [como os chamados são feitos](./cenarios/README.md).

---

## 🚪 O que subiu

| Serviço | Endereço | Para quê |
|---|---|---|
| **JupyterLab** | http://localhost:9161 | onde você trabalha |
| **Spark UI** | http://localhost:9162 | o painel do Spark, enquanto um notebook o mantém de pé |

Os dados ficam em `dados/bruto/eventos` (um CSV por dia) e o resumo da geração
em `dados/manifesto.json`. Os seus resultados vão para `resultados/` e `saida/`.

---

<!-- videos:inicio apoio -->
## 🎬 Cortes de apoio

Cortes rápidos sobre processamento distribuído e os limites de uma máquina só.

**Processamento distribuído**

- [Grandes Dados  O Gargalo da Sua Máquina Explicado](https://www.youtube.com/shorts/fvLcETEyRyE)
- [Como Spark Processa Dados  Particionamento é Essencial!](https://www.youtube.com/shorts/0MiaV2wY-gg)
- [Engenharia de Dados  Domine o Armazenamento Distribuído!](https://www.youtube.com/shorts/Mih933R15Qc)
- [Processamento Distribuído  A Nova Locomotiva da Humanidade](https://www.youtube.com/shorts/o0Tqy5DgRT0)
- [Data Centers e Computação Distribuída  Nova Era](https://www.youtube.com/shorts/eoNOCNRgxjU)

**Tipos de dados**

- [Engenheiro de Dados  Tudo sobre Tipagem de Dados](https://www.youtube.com/shorts/pyyE-6BX-rw)

**Streaming**

- [Streaming de Dados](https://www.youtube.com/shorts/4Sd3pMO16Ak)
<!-- videos:fim apoio -->

<!-- videos:inicio aprofundar -->
## Para aprofundar

Aulas do [Curso Big Data para Engenheiro de Dados](https://www.youtube.com/playlist?list=PLD3-a_5KsN3k7ZFM6GK-Ju7lf4grBcLtI) e da Jornada Engenheiro de Dados que não ficaram em nenhuma etapa da trilha.

**Engenharia de dados e data lake**

- [Aula 11 - O dia a dia do engenheiro de dados](https://www.youtube.com/watch?v=GXz5BNzqZlQ)
- [Zonas Data Lake](https://www.youtube.com/watch?v=LepiBOeFaIk)

**Processamento em larga escala**

- [Um pouco sobre processamento massivo paralelo](https://medium.com/@aquino.vale/um-pouco-sobre-processamento-massivo-paralelo-5111ea82dfce) — artigo
- [Capítulo 10 — A Inteligência Distribuída: Quando a Civilização Aprendeu a Pensar](https://medium.com/@aquino.vale/cap%C3%ADtulo-10-a-intelig%C3%AAncia-distribu%C3%ADda-quando-a-civiliza%C3%A7%C3%A3o-aprendeu-a-pensar-172bf7d74f24) — artigo
<!-- videos:fim aprofundar -->

Deixe seu like e comentário nos vídeos: isso ajuda e incentiva nosso trabalho.

---

## 📚 Material de apoio

* [📖 Glossário](./docs/glossario.md) — footprint, shuffle, colunar, workload... em português claro
* [🪟 Preparando o Windows](./docs/windows.md) — WSL2, Docker Desktop e `make`
* [✅ Checklist do aluno](./docs/checklist.md) — para marcar o que já fez
* [❓ FAQ](./docs/faq.md) — erros comuns e como resolver
* [⌨️ Comandos](./docs/comandos.md) — todo `make` e o que ele faz

---

## 🧰 Comandos do dia a dia

```bash
make ajuda          # lista todos os comandos
make status         # onde eu parei?
make conferir e=2   # fiz certo? confere uma etapa (aqui, a 2)
make progresso      # o seu placar
make cenarios       # os chamados do dia a dia (depois da trilha)
make derruba        # para tudo, MANTENDO o seu trabalho
make subir          # volta de onde parou
make diagnostico    # relatório completo para o instrutor
```

---

## 🤝 Contribuição

Contribuições são bem-vindas! Abra uma *issue* ou envie um *pull request*.

## 📜 Licença

Este projeto está licenciado sob a **Licença SUDOERS**.

---

# ➡️ Comece em [trilha/01_limite_da_maquina/README.md](./trilha/01_limite_da_maquina/README.md)
