#DESENVOLVA UMA LOGICA QUE LEIA O PESO E ALTURA DE UMA PESSOA, E CALCULE O IMC
#MOSTRE SEU STATUS, DE ACORDO COM A TABELA ABAIXO
#ABAIXO DE 18.5: ABAIXO DO PESO
#ENTRE 18.5 E 25: PESO IDEAL
#DE 25 ATE 30: SOBREPESO
# DE 30 ATE 40: OBESIDADE
#ACIMA DE 40: OBSIDADE MORBIDA

peso = float(input("Qual o seu peso?"))
altura = float(input("Qual a sua altura?"))
imc = peso / (altura ** 2)
if imc < 18.5:
    print ("O seu IMC é de {:.1f},\033[1;35m você esta abaixo do peso\033[m".format(imc))
elif imc >= 18.5 and imc <= 25:
    print ("O seu IMC é de {:.1f},\033[1;32m o seu peso esta ideal\033[m".format(imc))
elif imc >= 25 and imc <= 30:
    print (" O seu IMC é de {:.1f},\033[1;33m você esta acima do peso\033[m".format(imc))
elif imc >= 30 and imc <= 40:
    print (" O seu IMC é de {:.1f},\033[1;4;31m você esta com OBESIDADE\033[m".format(imc))
else:
    imc >40
    print ("O seu IMC é de {:.1f},\033[1;4;7;31m você esta com OBESIDADE MORBIDA\033[m".format(imc))
