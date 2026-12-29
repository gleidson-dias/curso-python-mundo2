''' Refaça o exercicio 51, lendo o primeiro termo e a razao de uma PA,
mostrando os 10 primeiros termos da programação usando a estrutura while'''


print('=-' * 20)
print('10 TERMOS DE UMA PA')
print('=-' * 20)
primeiro = int(input('Digite o primeiro termo: '))
razao = int(input('Digite a razão da PA: '))
termo = primeiro
cont = 1
while cont <= 10:
    print("{} ->".format(termo), end='')
    termo += razao
    cont += 1
print('FIM')
