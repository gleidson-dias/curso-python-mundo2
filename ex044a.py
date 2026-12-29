print("{:=^40}" .format(" LOJAS DIAS "))
preço = float(input("Preço das compras: R$"))
print(''' FORMAS DE PAGAMENTO
[1] à vista no dinheiro ou cheque
[2] à vista no cartâo
[3] 2x no cartão
[4] 3x ou mais no cartão''')
opção= int(input("Qual sua opção? "))
if opção == 1:
    total = preço - (preço * 10/100)
elif opção == 2:
    total = preço - (preço * 5/100)
elif opção == 3:
    total = preço / 2
    print(" a sua compra de {} dividida em 2x no cartão fica {}".format(preço,total))
elif opção == 4:
    total = preço + (preço * 20/100)
    totalparc = int(input("Quantas parcelas? "))
    parcela = total / totalparc
    print("A Sua compra sera parcelada em {}x de {:.2f} COM JUROS".format(totalparc,parcela))
else:
    total=preço
    print("OPÇÃO INVALIDADE DE PAGAMENTO")
print("A sua compra de R${:.2f} vai custar R$ {:.2f} no final.".format(preço,total))


