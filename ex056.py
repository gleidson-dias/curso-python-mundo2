#DESENVOLVA UM PROGRAMA QUE LEIA O NOME,IDADE E SEXO DE 4 PESSOAS.
#NO FINAL DO PROGRAMA MOSTRE:
#A MEDIA DE IDADE DO GRUPO
#QUAL O NOME DO HOMEM MAIS VELHO
#QUANTAS MULHERES TEM MENOS DE 20 anos
somaidade = 0
mediaidade = 0
maioridadehomem = 0
nomevelho = 0
totmulher20 = 0

for c in range(1, 5):
    print("\33[1;4;34m======== {}ª PESSOA ========\33[m ".format(c))
    nome = str(input("Qual o seu nome? ")).strip()
    idade = int (input("Qual a sua idade? "))
    sexo = str(input("Sexo [M/F]: ")).strip()
    soma += idade
    if p == 1 and sexo in "Mm":
        maioridadehomem = idade
        nomevelho = nome
    if sexo in "Mm" and idade > maioridadehomem:
        maioridadehomem = idade
        nomevelho = nome
        if sexo in "Ff" and idade < 20:
            totmulher20 += 1
mediaidade = somaidade / 4
print(f"A media do gupo é {soma}")
print(f"O home mais velho é : {maior}")
print("Ao todo sao {} mulheres com menos de 20 anos".format(totmulher20))