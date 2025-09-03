# Trabalho_1_pythonPython-Trabalho-1
🎲 Jogo de Adivinhação em Python
📌 Descrição
Um jogo interativo em que o computador escolhe aleatoriamente um número entre 1 e 20, e o jogador deve tentar adivinhar.
O programa fornece dicas se o número é maior ou menor do que o palpite do jogador.
O usuário pode desistir a qualquer momento digitando 0.

🚀 Como usar
Copie ou baixe este repositório.
Execute o programa no terminal:
python jogo_adivinhacao.py
Siga as instruções na tela.
✅ Estruturas utilizadas
🔁 Loop while
O jogo usa um loop while True para repetir as tentativas até que o jogador acerte ou desista.

🛑 Controle de fluxo (break e continue)
continue: utilizado quando o usuário digita algo inválido (vazio, letra ou número fora da faixa).
break: utilizado para encerrar o jogo quando o jogador acerta o número ou digita 0 para sair.
⌨️ Entrada de dados (input) com validações
Impede valores vazios ("").
Verifica se o valor é numérico (isdigit()).
Confere se o valor está na faixa correta (1 a 20).
Permite que o usuário desista digitando 0.
🌳 Condicionais (if, elif, else)
Usados para:
Verificar acerto do número.
Dar dicas se o número é maior ou menor.
Validar entradas.