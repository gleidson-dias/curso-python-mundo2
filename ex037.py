#ESCREVA UM PROGRAMA QUE LEIA UM NUMERO INTEIRO QUALQUER E PEÇA PARA O USUARIO ESCOLHER
#QUAL AREA SERA A BASE DA CONVERSÃO:
#BINARIO, OCTAL, HEXADECIMAL

numero=int(input("Digite um numero inteiro:"))
print("[1] Binario")
print("[2] Octal")
print("[3] Hexadecimal")
opção=int(input("Escolha uma opção:"))
if opção == 1:
    print(f" O numero {numero} em binario é {bin(numero)[2:]}")
elif opção == 2:
    print(f" O numero {numero} em octal é {oct(numero)[2:]}")
elif opção == 3:
    print(f" O numero {numero} em hexadecimal é {hex(numero)[2:]}")
else:
    print("Opção invalida")

