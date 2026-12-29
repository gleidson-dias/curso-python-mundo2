# CRIE UM PROGRAMA QUE LEIA O ANO DE NASCIMENTO DE SETE PESSOAS.NO FINAL,
# MOSTRE QUANTAS PESSOAS AINDA NAO ATIGIRAM A MAIORIDADE E QUANTAS JA SAO MAIORES
maiores = 0
menor = 0
from datetime import date
for c in range(1,8):
    ano = int(input("Que ano a pessoa numero {} nasceu?".format(c)))
    ano = date.today().year - ano
    if ano >= 18:
        maiores += 1
    else:
        menor += 1
print("\33[1;4;36m{} Pessoas são maiores de idade "
      "e {} são menores de idade\33[m".format(maiores, menor))



#from datetime import date
#atual = date.today().year
#maiores = 0
#menores = 0
#for c in range(1, 8):
#    ano = int(input('Qual o ano de nascimento? '))
#    idade = atual - ano
#    if idade >= 21:
#        maiores += 1
#    else:
#        menores += 1
#print(f'Temos {maiores} pessoas maiores de idade.')
#print(f'Temos {menores} pessoas menores de idade.')


