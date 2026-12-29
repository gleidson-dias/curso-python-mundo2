'''Crie um programa que leia dois valores e mostre um menu na tela:
[1] Somar
[2] Multiplicar
[3] Maior
[4] Novos numeros
[5] Sair do programa9'''

n1 = float(input(" Digite o primeiro valor:"))
n2 = float(input(" Digite o segundo valor:"))
print("Escolha uma opção\n"
"[1] Somar\n"
"[2] Multiplicar\n"
"[3] Maior\n"
"[4] Novos numeros\n"
"[5] Sair do programa")
escolha = int(input("Qual opção desejada: "))
while escolha != 5:
    if escolha == 1:
        soma = n1 + n2
        print(" O resultado da soma entre {} e {} é {} ".format(n1, n2, soma))
    if escolha == 2:
        multiplicação = n1 * n2
        print(" O resultado da multiplicação entre {} e {} é {} ".format(n1, n2, multiplicação))
    if escolha == 3:
        if n1 > n2:
            maior = n1
            menor = n2
        else:
            maior = n2
            menor = n1
        print("O número {} é maior que {}".format(maior, menor))
    if escolha == 4:
        n1 = float(input("Digite o primeiro novo valor: "))
        n2 = float(input("Digite o segundo novo valor: "))
    escolha = int(input("Qual opção desejada: "))