# ⌨️ Comandos

> ⬅️ [README principal](../README.md)

Todo `make` da disciplina e o que ele faz. A lista também sai com `make ajuda`.

## Ambiente

| Comando | O que faz |
|---|---|
| `make verificar` | confere Docker, portas e memória antes de subir |
| `make subir` | sobe o JupyterLab e gera o clickstream na primeira vez |
| `make status` | onde eu parei? o serviço e o resumo de cada etapa |
| `make carregar` | gera o clickstream (`args=--limpar` apaga e gera de novo) |
| `make derruba` | para o container, mantendo os dados e o seu trabalho |
| `make limpar` | para tudo e apaga o ambiente (os seus arquivos ficam) |
| `make consertar` | recria o container sem apagar os dados |
| `make logs` | segue os logs do serviço |
| `make diagnostico` | junta tudo que o instrutor precisa para ajudar |

## Trabalho e provas

| Comando | O que faz |
|---|---|
| `make jupyter` | mostra o endereço do JupyterLab |
| `make conferir e=1` | confere uma etapa (0 a 4), item por item |
| `make progresso` | o seu placar na trilha |
| `make gabarito e=1` | aplica a resposta pronta de uma etapa |
| `make refazer e=1` | apaga os seus resultados de uma etapa |

## Chamados do dia a dia

| Comando | O que faz |
|---|---|
| `make cenarios` | lista os chamados: abertos, resolvidos e dicas vistas |
| `make cenario c=j1` | abre o chamado `j1` (`c=0` desfaz os abertos) |
| `make dica c=j1` | a próxima dica |
| `make conferir c=j1` | resolveu? sem estragar o resto? |

## Manutenção (para quem mantém o repositório)

| Comando | O que faz |
|---|---|
| `make testar-trilha` | aplica o gabarito de cada etapa e confere |
| `make testar-cenarios` | abre, reprova e desfaz cada chamado (`s=PASTA` testa as soluções) |
| `make conferir-docs` | confere links, comandos `make` e arquivos citados |
