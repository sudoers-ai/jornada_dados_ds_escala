**O que está errado:** o script agrega a atividade, mas carrega junto colunas
de texto do evento (como `device_id` e `geohash`) que não fazem parte do
grão "cliente × dia". Texto de alta cardinalidade é o que mais pesa no parquet
e na memória.
