'''Faça um programa que mostre a tabuada de varios numeros, um de cada vez,
para cada valor digitado pelo o usuario. O programa sera interrompido
quando o usuario digitar um numero negativo'''

n = 0
while True:
    n = int(input('Digite um numero: '))
    if n < 0:
        break
    for c in range (1, 11):
        print(" {} x {} = {} ".format(n, c, n*c))