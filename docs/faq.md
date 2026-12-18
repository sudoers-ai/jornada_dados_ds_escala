# ❓ FAQ

> ⬅️ [README principal](../README.md)

**O JupyterLab não abre em http://localhost:9161.**
`make status`: o serviço tem que estar verde. Se não, `make subir`. No Windows,
confira que o Docker Desktop está aberto.

**`ModuleNotFoundError: No module named 'liga'`.**
O notebook foi aberto fora da pasta certa. Abra pelo painel da esquerda, dentro
de `notebooks/`. O `PYTHONPATH` do container aponta para a raiz do projeto.

**`make conferir e=1` diz que falta `resultados/01_limite.csv`.**
Rode o notebook da etapa 1 até a célula que salva o arquivo. A conferência lê o
arquivo salvo, não o que está na tela.

**O Spark demora para subir (etapa 3).**
A primeira célula sobe um processo Java dentro do container; leva alguns
segundos. Se não subir, `make status` e, se precisar, `make consertar`.

**A memória estourou / o notebook travou.**
Provavelmente você tentou carregar os seis meses de uma vez do jeito cru — é
justamente o que a etapa 1 mostra que não cabe. Reinicie o kernel
(Kernel → Restart) e use `liga.medir` (mede sem carregar tudo) ou o carregamento
colunar da etapa 2.

**Os números batem na minha máquina, vão bater na do professor?**
Sim. Os dados são determinísticos (semente e data de referência fixas) e o
orçamento é o limite de memória do container, igual para todos. A prova disso é
o `python tests/dados_iguais.py`.

**Quero recomeçar uma etapa do zero.**
`make refazer e=N` apaga os seus resultados daquela etapa.

**Como gerar os dados de novo?**
`make carregar args=--limpar` apaga e regenera o clickstream.

Não achou aqui? `make diagnostico` e mande a saída ao instrutor.
