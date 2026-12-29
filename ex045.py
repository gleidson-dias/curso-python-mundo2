#CRIE UM PROGRAMA QUE FAÇA O COMPUTADOR JOGAR JOKENPO COM VOCE:

from random import randint

jogador = input("Escolha pedra, papel ou tesoura: ").lower()

computador = randint(1, 3)

if computador == 1:
    computador = "pedra"
elif computador == 2:
    computador = "papel"
else:
    computador = "tesoura"

print(f"Você escolheu {jogador}")
print(f"O computador escolheu {computador}")

if jogador == computador:
    print("EMPATE!")

elif (jogador == "pedra" and computador == "tesoura") or \
     (jogador == "papel" and computador == "pedra") or \
     (jogador == "tesoura" and computador == "papel"):
    print("VOCÊ GANHOU!")

else:
    print("O COMPUTADOR GANHOU!")