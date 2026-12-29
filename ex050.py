# DESENVOLVA UM PROGRAMA QUE LEIA SEIS NUMEROS INTEIROS E MOSTRE A SOMA APENAS DAQUELES,
# QUE FOREM PARES. SE O VALOR DIGITADO FOR IMPAR DESCONSIDERE-O:

soma = 0
cont = 0
for c in range(1, 7):
    num = int(input('Digite {} valor:'.format(c)))
    if num % 2 == 0:
        soma += num
        cont += 1
print("Você informou {} pares e a soma deles é {}".format(cont, soma))






#soma = 0
#for c in range(0,6):
#    numero=int(input("digite um numero: "))
#    if numero % 2 == :0
#        soma += numero
#print(soma) #precisa estar fora do for para mostrar apenas o resultado


#soma = 0
#for c in range(0, 6):
#    numero = int(input("Digite um número: "))
#    if numero % 2 == 0:
#        soma += numero
#print(soma)
