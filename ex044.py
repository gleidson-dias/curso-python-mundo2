# ELABORE UM PROGRAMA QUE CALCULE O VALOR A SER PAGO PO UM PRODUTO, CONSIDERANDO
#O SEU PREÇO NORMAL E CONDIÇÃO DE PAGAMENTO:
# - A VISTA/DINHEIRO/CHEQUE: 10% DE DESCONTO
# - A VISTA NO CARTAO: 5% DE DESCONTO
# - EM ATE 2x NO CARTAO: PREÇO NORMAL
# - 3x OU MAIS NO CARTAO: 20%  DE JUROS
valor = float(input(" O produto custa: R$ "))
pagamento =str(input("Qual a forma de pagamento:"))
if pagamento == "A vista no dinheiro" or pagamento == "em cheque":
    desconto = valor*10/100
    novo = valor-desconto
    print(" O valor do produto custa R$ {} se a forma de pagamento for {} o produto fica R$ {:.2f}"
          .format(valor,pagamento,novo))
elif pagamento == "A vista no cartao":
    desconto = valor*5/100
    novo = valor-desconto
    print(" O valor do produto custa R$ {} se a forma de pagamento for {} o produto fica R$ {:.2f}"
          .format(valor,pagamento,novo))
elif pagamento == "2x no cartao":
    valor=valor
    print("Voce nao tem desconto em 2x no cartao, o produto fica R$ {:.2f}".format(valor))
elif pagamento == "3x no cartao":
    juros = valor*20/100
    novo = valor+juros
    print("O valor do produto é R$ {:.2f} com o juros fica R${:.2f}".format(valor,novo))

