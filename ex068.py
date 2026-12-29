'''Faça um programa que jogue PAR ou IMPAR com o computador.
O jogo so sera interrompido quando o usuario PERDER, mostrando o total
de vitorias consecutivas que ele conquistou no final do jogo.'''

from random import randint

v = 0
while True:
    jogador = int(input('Diga um valor: '))
    computador = randint(0, 10)
    total = jogador + computador
    tipo = ' '
    while tipo not in 'PI':
        tipo = str (input("Par ou Impar? [P/I] ")) .upper()[0]
    print(f"Você jogou {jogador} e o computador jogou {computador}. O total  foi {total}")
    print("DEU PAR" if total % 2 == 0 else "DEU IMPAR")
    if tipo == 'P':
        if total % 2 == 0:
            print("VOCÊ GANHOU")
            v += 1
        else:
            print("VOCÊ PERDEU")
            break
    elif tipo == 'I':
        if total % 2 == 1:
            print("VOCÊ GANHOU")
            v += 1
        else:
            print("VOCÊ PERDEU")
            break
    print('Vamos jogar novamente...')