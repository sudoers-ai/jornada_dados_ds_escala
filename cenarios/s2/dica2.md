**O que o padrão quebra:** cortar o aparelho quente em 50 linhas joga fora
contas — e contar distintos exige ver **todas** as linhas daquele aparelho,
não uma parte. Skew é um problema de **desempenho** (a chave quente concentra
trabalho), não uma licença para descartar dados. Quem trata skew redistribui o
trabalho (particiona/"salga" a chave), mas no fim conta tudo.
