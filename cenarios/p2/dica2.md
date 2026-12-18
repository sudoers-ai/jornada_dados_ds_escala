**O que o padrão quebra:** as partições precisam **ladrilhar** os dias — cada
dia em exatamente uma. Olhe os índices do fatiamento: o fim de uma partição e o
começo da seguinte estão pegando o mesmo arquivo. É um erro clássico de borda
de partição: intervalo com as duas pontas incluídas.
