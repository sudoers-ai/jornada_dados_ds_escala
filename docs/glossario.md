# 📖 Glossário

> ⬅️ [README principal](../README.md)

**Clickstream.** O registro dos cliques e eventos dos usuários (page_view,
busca, add ao carrinho, compra...), um evento por linha. É o dado desta
disciplina: seis meses dele, em volumes crescentes.

**Footprint (de memória).** Quanta RAM um DataFrame ocupa de verdade, contando o
texto (`df.memory_usage(deep=True)`). Texto em `object` ocupa muito; o mesmo
texto como `category` ocupa pouco.

**Orçamento.** O limite de memória que a análise tem para trabalhar. Aqui é o
`mem_limit` do container, que simula o que um notebook de 8 GB tem livre. A
etapa 1 mede o footprint de cada volume contra esse orçamento.

**Formato colunar (parquet).** Um formato que guarda os dados por coluna, não por
linha. Permite ler só as colunas que você precisa (leitura seletiva) e comprime
melhor. O oposto do CSV, que é por linha e tudo texto.

**Processamento distribuído.** Dividir o trabalho entre vários executores, em uma
ou mais máquinas, para processar o que não cabe numa só. O Spark é a ferramenta
desta disciplina.

**Shuffle.** O passo em que o processamento distribuído **move dados entre os
executores** — por exemplo, para juntar num mesmo executor todas as linhas de um
cliente antes de contá-las. É o passo caro; no plano do Spark aparece como
`Exchange`.

**Plano de execução.** O que o Spark (ou o banco) pretende fazer, antes de fazer.
`df.explain()` mostra o plano; é nele que você acha o shuffle.

**Partição.** Um pedaço dos dados que um executor processa de uma vez. O número e
o tamanho das partições afetam a memória e a velocidade.

**Amostragem e agregação prévia.** Dois jeitos de evitar distribuir: trabalhar com
uma amostra representativa, ou pré-agregar (como a atividade diária por cliente)
para reduzir o volume antes da análise.

**Workload analítico.** O tipo de trabalho sobre os dados: consultas, preparação
de atributos, treino e inferência de modelos. A matriz da etapa 4 compara
alternativas para um workload da Liga.

**Lote (batch) × fluxo contínuo (streaming).** Processar tudo de uma vez, de tempos
em tempos (lote), ou evento a evento, à medida que chegam (fluxo). A escolha vem
da defasagem que a decisão de negócio aceita. Nesta disciplina, streaming é
teoria (entra na matriz).
