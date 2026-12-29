# A CONFEDERAÇÃO NACIONAL DE NATAÇÃO PRECISA DE UM PROGRAMA QUE LEIA O ANO DE NASCIMENTO
# DE UM ATLETA E MOSTRE SUA CATEGORIA, DE ACORDO COM A IDADE
# ATE 9 ANOS : MIRIM
# ATE 14 ANOS : INFATIL
# ATE 19 ANOS : JUNIOR
# ATE 20 ANOS : SENIOR
#ACIMMA: SENIOR
from datetime import date
atual = date.today().year
ano=int(input("Digite o ano de nascimento:"))
idade= atual - ano
print( "A SUA CATEGORIA É")
print("Você tem {} anos".format(idade))
if idade<=9:
    print("MIRIM")
elif idade >=9 and idade <=14:
    print("INFANTIL")
elif idade >=14 and idade <=19:
    print("JUNIOR")
elif idade >=19 and idade <=20:
    print("SEMI PROFISSIONAL")
elif idade >=35:
    print("APOSENTADO")
else:
    idade >=20
    print("PROFISSIONAL")

