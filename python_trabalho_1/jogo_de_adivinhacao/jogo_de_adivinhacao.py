import random

print("🎲 Bem-vindo ao Jogo de Adivinhação! 🎲")
print("O computador escolherá um número entre 1 e 20 e você terá que adivinhar!")
print("Você pode sair digitando '0' a qualquer momento.\n")

numero_secreto = random.randint(1, 20)
tentativas = 0

while True:  
    entrada = input("Digite seu palpite (entre 1 e 20): ")

    if entrada.strip() == "":
        print("⚠️ Você não digitou nada! Tente novamente.")
        continue  

    if not entrada.isdigit():
        print("⚠️ Digite apenas números inteiros.")
        continue

    palpite = int(entrada)

    if palpite == 0:
        print("👋 Você desistiu do jogo. Até a próxima!")
        break

    if palpite < 1 or palpite > 20:
        print("⚠️ O número deve estar entre 1 e 20.")
        continue

    tentativas += 1

    if palpite == numero_secreto:
        print(f"🎉 Parabéns! Você acertou em {tentativas} tentativa(s)!")
        break
    elif palpite < numero_secreto:
        print("🔼 Tente um número maior!")
    else:
        print("🔽 Tente um número menor!")