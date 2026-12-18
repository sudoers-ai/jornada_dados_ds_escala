# ✅ Checklist do aluno

> ⬅️ [README principal](../README.md)

Marque cada item **só depois de ver a evidência**. `make status` mostra onde
você parou; `make conferir e=N` confere a etapa `N`, item por item.

### 0) Ambiente

* [ ] **Windows:** segui o guia [Preparando o Windows](./windows.md) e estou no Ubuntu (WSL)
* [ ] `make verificar` terminou sem ❌
* [ ] `make subir` terminou com **Tudo no ar**
* [ ] `make conferir e=0`: **Etapa 0 conferida**
* [ ] http://localhost:9161 abre o JupyterLab na pasta `notebooks`

### 1) O limite da máquina

* [ ] Medi os 6 volumes com `liga.medir` e salvei `resultados/01_limite.csv`
* [ ] Sei em que mês o pandas passa do orçamento
* [ ] Escrevi `resultados/01_resposta.md`
* [ ] `make conferir e=1`: **Etapa 1 conferida**

### 2) Antes de distribuir

* [ ] Vi a memória cair do jeito cru para o colunar
* [ ] A análise dos 6 meses coube e deu o mesmo resultado
* [ ] `make conferir e=2`: **Etapa 2 conferida**

### 3) O dado que viaja

* [ ] Rodei a análise no Spark e achei o shuffle no plano
* [ ] O resultado do Spark é igual ao do pandas
* [ ] Escrevi `resultados/03_shuffle.md`
* [ ] `make conferir e=3`: **Etapa 3 conferida**

### 4) A matriz

* [ ] Montei a matriz com as minhas medidas
* [ ] Escrevi `resultados/04_recomendacao.md` com a recomendação e o limite
* [ ] `make conferir e=4`: **Etapa 4 conferida**
* [ ] `make progresso` mostra **4 de 4**

### 5) Chamados do dia a dia

* [ ] `make cenarios` lista os chamados (🟢 Júnior, 🟡 Pleno, 🔴 Sênior)
* [ ] 🟢 `make cenario c=j1` e `make conferir c=j1`: **resolvido**
* [ ] 🟢 `make conferir c=j2` e `make conferir c=j3`: resolvidos
* [ ] 🟡 `make cenario c=p1` … `c=p3` e `make conferir c=p1` … `c=p3`: resolvidos
* [ ] 🔴 `make cenario c=s1` … `c=s3` e `make conferir c=s1` … `c=s3`: resolvidos

### Ao fim de cada aula

* [ ] Salvei os notebooks (`Ctrl + S`)
* [ ] `make derruba` (mantém o seu trabalho)
