**O que está errado:** o "ajuste para fazer abrir" foi limitar a leitura
(`nrows=`) ou ler só o primeiro arquivo. O arquivo não abre porque carregar
seis meses de uma vez no pandas estoura a memória — não porque o arquivo esteja
quebrado. Limitar a leitura faz abrir, mas joga fora a maior parte das compras.
