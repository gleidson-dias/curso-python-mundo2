'''Crie um programa que lei varios numeros inteiros pelo o teclado.
No final da execução, mostre a media entre todos os valores e qual foi o maior e menor
valores ditos.O programa deve pergintar ao usuario se ele quer ou nao continuar'''

resp = 's'
soma = quant = media = maior = menor = 0
while resp in 'Ss':
    num = int(input("Digite um numero:"))
    soma += num
    quant += 1
    if quant == 1:
        maior = menor = num
    else:
        if num > maior:
            maior = num
            if num < menor:
                menor = num
    resp = str(input("Quer continuar? [S/N]")).upper().strip()[0]
media = soma / quant
print("Voce digitou {} numeros e a media foi {}".format(quant, media))
print("O maior valor foi {} e o menor valor foi {}".format(maior, menor))