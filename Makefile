# ==========================================================================
# Liga Sudoers - Advanced Analytics em Escala - atalhos
#
#   make ajuda      lista tudo
#
# Dois atalhos acompanham a trilha inteira:
#   make status          onde eu parei?  (o serviço e o resumo de cada etapa)
#   make conferir e=N    fiz certo?      (uma etapa, item por item)
# ==========================================================================
.DEFAULT_GOAL := ajuda
SHELL := /bin/bash
DC    := docker compose
NO_JUPYTER := $(DC) exec -T jupyter

# as pecas comuns da familia (imagens + momento): instalar, atualizar,
# restaurar-momento, conferir-momento, liga-momento-instalado.
# Esta disciplina NAO tem banco: o momento (o universo da Liga) vem imutavel
# na imagem liga-dados, num volume, e a extensao do clickstream so o le. Por
# isso o "banco" do liga.mk aponta para o servico jupyter, e o momento e
# lido/conferido por gerador.momento.
LIGA_SERVICO_BANCO := liga-dados
LIGA_VOLUME_BANCO  := momento
LIGA_CMD_MOMENTO   := $(NO_JUPYTER) python -m gerador.momento qual
LIGA_CMD_CONFERIR  := $(NO_JUPYTER) python -m gerador.momento conferir
include liga.mk

export UID := $(shell id -u)
export GID := $(shell id -g)

# o Spark precisa que o UID dos containers exista em /etc/passwd (no runner e
# 1001, fora da imagem): geramos ferramentas/.passwd e o montamos no compose.
$(shell RUNUID=$(UID) RUNGID=$(GID) bash scripts/passwd.sh 2>/dev/null)
$(shell [ -f .env ] || cp .env.example .env 2>/dev/null)
-include .env
export PORTA_JUPYTER PORTA_SPARK_UI

.PHONY: ajuda verificar instalar subir carregar status derruba limpar logs consertar diagnostico \
        jupyter conferir progresso gabarito refazer testar-trilha \
        cenario dica cenarios testar-cenarios conferir-docs testar-docs \
        testar-sem-solucao testar-com-solucao

ajuda:  ## mostra esta ajuda
	@echo ""
	@echo "  Liga Sudoers - Advanced Analytics em Escala"
	@echo "  ---------------------------------------------------------------"
	@grep -hE '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-16s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "  Etapas do make conferir e=N: 0 ambiente, 1 limite da máquina,"
	@echo "  2 antes de distribuir, 3 dado que viaja, 4 matriz"
	@echo "  Chamados do dia a dia (depois da trilha): make cenarios"
	@echo ""

# ---------------------------------------------------------------- ambiente
verificar:   ## confere Docker, portas e memoria ANTES de subir
	@bash scripts/verificar.sh

subir:       ## baixa o que falta, sobe o JupyterLab e gera o clickstream na primeira vez
	$(DC) up -d
	@echo "aguardando o container ficar pronto..."
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh
	@echo ""
	@echo "  Tudo no ar. Abra o JupyterLab: http://localhost:$(or $(PORTA_JUPYTER),9161)"
	@echo "  Primeira vez? Continue em trilha/01_limite_da_maquina/README.md"
	@echo "  Voltando?     make status mostra onde você parou"
	@echo ""

carregar:    ## gera o clickstream (args=--limpar apaga e gera de novo)
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh $(args)

status:      ## onde eu parei? o serviço e o que já foi feito em cada etapa
	@bash scripts/status.sh

derruba:     ## para o container (MANTEM os dados e o seu trabalho)
	$(DC) down

limpar:      ## para tudo e APAGA o ambiente (os seus arquivos continuam na pasta)
	@SIM=$(SIM) bash scripts/limpar.sh

logs:        ## segue os logs do serviço (make logs)
	$(DC) logs -f $(s)

consertar:   ## recria o container (NAO apaga os dados)
	$(DC) up -d --force-recreate
	@bash scripts/esperar.sh

diagnostico: ## junta tudo que o instrutor precisa para te ajudar
	@bash scripts/diagnostico.sh

# ---------------------------------------------------------------- trabalho
jupyter:     ## mostra o endereco do JupyterLab
	@echo "  http://localhost:$(or $(PORTA_JUPYTER),9161)"

# ---------------------------------------------------------------- provas
conferir:    ## fiz certo? uma etapa (e=1) ou um chamado (c=j1)
	@if [ -n "$(e)" ]; then \
	   bash scripts/conferir.sh "$(e)"; \
	 elif [ -n "$(c)" ]; then \
	   bash scripts/cenario.sh conferir "$(c)"; \
	 else \
	   echo "uso: make conferir e=N  (etapa 0 a 4)  ou  make conferir c=j1  (chamado)"; \
	 fi

progresso:   ## o seu placar: o que já está pronto na trilha
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) python -m liga.progresso

gabarito:    ## aplica a RESPOSTA pronta de uma etapa (make gabarito e=1)
	@test -n "$(e)" || (echo "uso: make gabarito e=N   (N de 1 a 4)" && exit 1)
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) python -m liga.gabarito $(e)

refazer:     ## apaga os seus resultados de uma etapa (make refazer e=1)
	@test -n "$(e)" || (echo "uso: make refazer e=N" && exit 1)
	@$(NO_JUPYTER) bash -c 'rm -f resultados/0$(e)_* ; [ "$(e)" = 2 ] && rm -rf saida/atividade.parquet ; [ "$(e)" = 3 ] && rm -rf saida/atividade_spark ; true'
	@echo "resultados da etapa $(e) apagados."

# ---------------------------------------------------------------- chamados do dia a dia
cenario:     ## abre um chamado do dia a dia (make cenario c=j1); c=0 desfaz os abertos
	@test -n "$(c)" || (echo "uso: make cenario c=j1   (c=0 desfaz os abertos; a lista: make cenarios)" && exit 1)
	@bash scripts/cenario.sh abrir "$(c)"

dica:        ## a proxima dica de um chamado (make dica c=j1)
	@test -n "$(c)" || (echo "uso: make dica c=j1" && exit 1)
	@bash scripts/cenario.sh dica "$(c)"

cenarios:    ## os chamados do dia a dia: abertos, resolvidos e as dicas vistas
	@bash scripts/cenario.sh listar

# ---------------------------------------------------------------- manutencao
testar-trilha:   ## (manutencao) aplica o gabarito de cada etapa e confere
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) python tests/testar_trilha.py $(args)

testar-cenarios: ## (manutencao) abre, reprova e desfaz cada chamado; s=PASTA testa tambem as solucoes
	@bash scripts/esperar.sh
	@rm -rf saida/solucoes; if [ -n "$(s)" ]; then mkdir -p saida && cp -r "$(s)" saida/solucoes; fi
	@$(NO_JUPYTER) python tests/testar_cenarios.py $(if $(s),--solucoes saida/solucoes); r=$$?; rm -rf saida/solucoes; exit $$r

conferir-docs:   ## (manutencao) confere links, comandos make e arquivos citados
	@$(NO_JUPYTER) python tests/conferir_docs.py 2>/dev/null || python3 tests/conferir_docs.py

testar-docs:     ## (manutencao) sentinela da familia + links, comandos make e etapas da documentacao
	@python3 checar_familia.py
	@python3 tests/conferir_docs.py
	@$(MAKE) --no-print-directory conferir-videos

# -------------------------------------------------------- provas (publico/privado)
testar-sem-solucao: ## (prova publica) etapas e chamados reprovam sem nada feito + docs
	@[ "$$CI" = "true" ] || [ "$$SIM" = "1" ] || { \
	  echo ""; \
	  echo "  Este teste apaga o seu trabalho em resultados/, saida/atividade.parquet"; \
	  echo "  e saida/atividade_spark."; \
	  echo "  Para rodar mesmo assim: SIM=1 make testar-sem-solucao"; \
	  echo ""; exit 1; }
	@$(MAKE) --no-print-directory subir
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) python tests/testar_trilha.py --so-reprova
	@$(NO_JUPYTER) python tests/testar_cenarios.py
	@$(MAKE) --no-print-directory testar-docs

testar-com-solucao: subir ## (prova privada) aplica as solucoes: aprovam, e as erradas reprovam (SOLUCOES=<pasta>)
	@test -n "$(SOLUCOES)" || (echo "uso: make testar-com-solucao SOLUCOES=<pasta das solucoes>" && exit 1)
	@test -d "$(SOLUCOES)" || { echo "  A pasta das solucoes nao existe: $(SOLUCOES)"; exit 1; }
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) python tests/testar_trilha.py
	@rm -rf saida/solucoes; mkdir -p saida && cp -r "$(SOLUCOES)" saida/solucoes
	@$(NO_JUPYTER) python tests/testar_cenarios.py --solucoes saida/solucoes; r=$$?; rm -rf saida/solucoes; exit $$r
