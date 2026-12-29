'''Melhore o jogo do DESAFIO 28
onde o computador vai pensar em um numero entre 0 e 10.
So que agora o jogador vai ter que adivinhar ate acertar
mostrando no final quantos palpites foram necessarios para acertar'''

from random import randint
quantidade = 1
computador = randint(0,10)
print("\33[1;34m-=-\33[m"*20)
print("\33[1;34m Vou pensar em um numero entre 0 e 10. Tente adivinhar...\33[m")
print("\33[1;34m-=-\33[m"*20)
jogador = int(input("\33[1;33mEm qual numero pensei?\33[m"))
while jogador != computador:
    jogador = int(input("\33[1;33mEm qual numero pensei?\33[m"))
    if jogador != computador:
        quantidade += 1
print("\33[1;4;32mParabens você acertou, meu numero foi {} e foi preciso {} tentativas\33[m".format(computador, quantidade))







'''from random import randint
from time import sleep
computador = randint(0,10)
print("-=-"*20)
print(" Vou pensar em um numero entre 0 e 5. Tente adivinhar...")
print("-=-"*20)
while jogador != computador:
jogador = int(input("Em qual numero pensei?"))
print("PROCESSANDO...")
sleep(1)
if jogador == computador:
    print("Voce acertou,PARABENS VOCE VENCEU")
else:
    print("Voce errou o numero escolhido foi {},tente novamente".format(computador))'''
