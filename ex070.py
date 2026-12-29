'''Crie um programa que leia o nome e o preço de varios produtos. O programa
devera perguntar se o usuario vai continuar ou nao. No final, mostre:

A : Qual é o total gasto na compra.
B: Quantos produtos custam mais de R$1.000.
C: Qual é o nome do produto mais barato.'''

total = totmail = menor = cont = 0
barato = ' '
while True:
    produto = str(input('Nome do produto: '))
    preço = float (input("Preço : R$"))
    cont += 1
    total += preço
    if preço > 1000:
        totmail += 1
    if cont == 1 or preço < menor:
        menor = preço
        barato = produto
    resp = ' '
    while resp not in 'SN':
        resp = str(input('Quer continuar? [S/N] :')).strip().upper()[0]
    if resp == 'N':
        break
print("FIM DO PROGRAMA")
print(f"O total da compra foi R${total}")
print(f"Temos {totmail} produtos custando mais de R$1.000,")
print(f"O produto mais barato foi o {barato} que  custa R${menor} ")
