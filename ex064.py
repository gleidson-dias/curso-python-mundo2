''' Crie um programa que leia varios numeros inteiros pelo o teclado. O programa
so vai parar quando digitar '999' que é a condição de parada.
No final mostre quantos numeros foram digitados e qual foi a soma entre eles'''

n = cont = soma = 0
n = int(input("Digite um numero: "))
while n != 999:
    soma += n
    cont += 1
    n = int(input("Digite um numero: "))
print("VOCÊ ENCERROU SUA SEQUENCIA, VOCÊ DIGITOU {} NUMEROS E A SOMA DELES FOI {}".format(cont, soma))

