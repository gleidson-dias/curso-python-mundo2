# ESCREVA UM PROGRAMA QUE LEIA DOIS INTEIROS E COMPARE-OS MOSTRANDO NA TELA UMA MENSAGEM
# O PRIMEIRO VALOR É MAIOR
# O SEGUNDO VALOR É MENOR
# NAO EXISTE UM VALOR MAIOR, OS DOIS SÃO IGUAIS

n1=int(input("Digite um numero inteiro:"))
n2=int(input("Digite um numero inteiro:"))
if n1 > n2:
    print("O numero {} é maior que o numero {}".format(n1,n2))
elif n2 > n1:
    print("O numero {} é maior que o numero {}".format(n2,n1))
else:
    n1==n2
    print("Os dois numeros sao iguais")