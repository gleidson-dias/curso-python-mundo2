#FAÇA UM PROGRAMA QUE CALCULE A SOMA ENTRE TODOS OS NUMEROS IMPARES QUE SAO MULTIPLOS DE TRÊS
#E QUE SE ENCONTRAM NO INTERVALO DE 1 ATE 500

soma = 0
cont = 0
for c in range(1, 501, 2):
    if c % 3 == 0:
        soma += c
        cont += 1
print("A soma dos {} é de {}".format(cont, soma))




#n=0
#for c in range(1,501):
#    if c% 2 ==0!=0 and c%3==0:
#        n += c

#soma = 0

#for numero in range(1, 501):
#    if numero % 2 != 0 and numero % 3 == 0:
#        soma += numero

#print(f"A soma dos números é {soma}")


