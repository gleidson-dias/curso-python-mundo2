#FAÇA UM PROGRAMA QUE LEIA O ANO DE NASCIMENTO DE UM JOVEM E INFORME, DE ACORODO COM SUA IDADE
# - SE ELE AINDA VAI SE ALISTAR AO SERVIÇO MILITAR
# - SE É A HORA DE SE ALISTAR
# - SE JA PASSOU DO TEMPO DO ALISTAMENTO
#SE PROGRAMA TAMBEM DEVERA MOSTRAR O TEMPO QUE FALTA OU PASSOU DO PRAZO
from datetime import date
atual = date.today().year
nascimento=int(input("Qual ano você nasceu? "))
idade = atual - nascimento
falta = 18 - idade
if idade < 18:
    print("Você ainda tem {} anos, não precisa se alistar". format(idade))
    print("Ainda falta {} anos para voce se alistar".format(falta))
elif idade == 18:
    print("Você completou {} anos esta na hora de se alistar".format(idade))
elif idade > 18:
    print("Você ja tem {} anos, ja passou do tempo de alistamento".format(idade))




