#ESCREVA UM PROGRAMA PARA APROVAR O EMPRESTIMO BANCARIO PARA A COMPRA DE UMA CASA.
#O PROGRAMA VAI PERGUNTAR O VALOR DA CASA, O SALARIO DO COMPRADOR E EM QUANTOS ANOS ELE VAI PAGAR
#CALCULE O VALOR DA PRESTAÇÃO MENSAL, SABENDO QUE ELA NÃO PODE EXCEDER 30% DO SALARIO OU ENTAO
# O EMPRESTIMO SERA NEGADO

print("\33[1;4;32m BEM VINDO AO SEU BANCO \33[m")
casa= float(input("E qual o valor dessa compra? R$"))
salario= float(input("Qual é o seu salario? R$"))
anos= int(input("Em quantos anos deseja pagar?"))
prestação = casa/ (anos*12)
minimo = salario * 30 / 100
print("Para pagar uma casa de R${:.2f} em {} anos".format(casa,anos), end='')
print("a prestação sera de R${:.2f}".format(prestação))
if prestação <= minimo:
    print("Emprestimo pode ser CONCEDIDO")
else:
    print("Emprestimo NEGADO")
