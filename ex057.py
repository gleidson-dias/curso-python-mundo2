'''Faça um programa que leia o SEXO de uma pessoa, mas só aceite se
os valores forem "M" ou "F".
 Caso esteja errado peça a digitação novamente ate ter um valor correto'''


sexo =  str(input('Digite seu sexo: [M/F] ')).upper().strip()[0]
while sexo not in 'MnFf':
    sexo = str (input('Dados unválidos Digite seu sexo: ')).upper().strip()[0]
print("Sexo {} registrado com sucesso!".format(sexo))




