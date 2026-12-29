'''Crie um programa que leia a idade e o sexo de varias pessoas.
A cada pessoa pessoa cadastrada o programa devera perguntar ao usuario se ele quer
continuar. No final, mostre:

A = Quantas pessoas tem mais de 18 anos
B = Quantos homens foram cadastrados
c = Quantas mulheres tem menos de 20 anos'''

tot18 = totH = totM20 = 0
while True:
    idade = int(input('Digite sua idade: '))
    sexo = ' '
    while sexo not in 'MF':
        sexo = str(input("Digite seu sexo [M/F]: ")).strip().upper()[0]
    if idade >= 18:
        tot18 += 1
    if sexo == 'M':
        totH += 1
    if sexo == 'F' and idade < 20:
         totM20 += 1
    resp = ' '
    while resp not in 'SN':
        resp = str(input('Quer continuar? [S/N] :')).strip().upper()[0]
    if resp == 'N':
         break
print(f"O total de pessoas com mais de 18 anos foi de {tot18}")
print(f"Ao todo foram {totH} homens cadastrados")
print(f"E temos {totM20} mulheres com menos de 20 anos0")




