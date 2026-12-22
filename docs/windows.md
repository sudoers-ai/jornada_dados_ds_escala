# 🪟 Preparando o Windows

> ⬅️ [README principal](../README.md)

Este repositório roda em Linux. No Windows, isso se resolve com o **WSL2**: um
Linux de verdade dentro do Windows, mantido pela Microsoft. Você prepara uma vez
e usa na disciplina inteira. São quatro passos, cerca de 20 minutos.

| Passo | O que instala | Onde |
|---|---|---|
| 1 | WSL2 com Ubuntu | PowerShell |
| 2 | Docker Desktop, ligado ao WSL | Windows |
| 3 | `make` e `git` | terminal do Ubuntu |
| 4 | O repositório | terminal do Ubuntu |

> ⚠️ **A regra que evita quase todos os problemas:** depois do passo 1, **todos
> os comandos da trilha são digitados no terminal do Ubuntu**, nunca no
> PowerShell. O JupyterLab, esse sim, você abre no navegador do Windows.

## Passo 1 — WSL2 com Ubuntu

No **PowerShell como administrador**:

```powershell
wsl --install
```

**Reinicie o computador.** Depois, o Ubuntu abre e pede um usuário e uma senha
do Linux (anote a senha; ao digitá-la nada aparece, é normal). Confira com
`wsl -l -v`: o Ubuntu tem que estar em **VERSION 2**.

## Passo 2 — Docker Desktop

Instale o **Docker Desktop para Windows**
(https://www.docker.com/products/docker-desktop), abra, e em **Settings →
Resources → WSL Integration** ligue a chave do **Ubuntu** (*Apply & restart*).
No terminal do Ubuntu, `docker --version` e `docker compose version` têm que
responder.

> O Docker Desktop precisa estar **aberto** sempre que você for trabalhar.

## Passo 3 — `make` e `git`

No terminal do Ubuntu:

```bash
sudo apt update && sudo apt install -y make git
```

## Passo 4 — O repositório, dentro do Linux

Digite uma linha de cada vez:

```bash
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/jornada_dados_ds_escala.git
cd jornada_dados_ds_escala
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

> ⚠️ **Clone dentro do Linux (`~`), não numa pasta do Windows (`/mnt/c/...`).**
> O Docker fica lento lendo o disco do Windows, e os finais de linha podem
> quebrar os scripts.

Pronto. Volte ao README e siga do passo **[3. Confira o terreno](../README.md#3-confira-o-terreno)** (`make verificar`).

## Dicas no Windows

- **JupyterLab:** no navegador do Windows, em **http://localhost:9161**. A porta
  é a **9161** (e não a 8888 de costume) para não brigar com um Jupyter que você
  já tenha.
- **Spark UI:** http://localhost:9162, enquanto um notebook tem o Spark de pé.
- **Colar no terminal:** `Ctrl+Shift+V` ou botão direito.
- **Ao fim da aula:** `make derruba` para os containers e mantém o seu trabalho.

## 🆘 Problemas comuns

| O que apareceu | O que fazer |
|---|---|
| `make: command not found` | abra o terminal do **Ubuntu**; se já está nele, refaça o passo 3 |
| `Cannot connect to the Docker daemon` | abra o Docker Desktop e espere a baleia parar |
| Tudo muito lento | rode `pwd`: se começar com `/mnt/`, clone de novo dentro de `~/jornada` |
| `ports are not available` no `make subir` | outra coisa usa a 9161/9162; edite o `.env` (`nano .env`), troque a porta e rode `make subir` de novo |
| O computador fica sem memória | feche o que não usa; o laboratório cabe em ~2 GB |

Não resolveu? `make diagnostico` no Ubuntu e mande a saída ao instrutor.
Veja também o [FAQ](./faq.md).
