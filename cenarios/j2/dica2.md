**O que está errado:** o script usa a data de HOJE da máquina
(`datetime.now()` / `today()`) como fim da janela. Como hoje é muitos meses
depois do fim dos dados, a janela cai fora do histórico e volta vazia. E, em
qualquer dia, o resultado dependeria do relógio do computador.
