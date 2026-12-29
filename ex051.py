# DESENVOLVA UM PROGRAMA QUE LEIA O PRIMEIRO TERMO E A RAZÃO DE UMA P.A .
# NO FINAL, MOSTRE OS 10 PRIMEIROS TERMOS DESSA PROGRESSÃO

primeiro = int(input("Digite o primeiro termo: "))
razao = int(input("Digite a razao: "))
decimo = primeiro + (10 - 1) * razao
for c in range(primeiro, decimo + razao, razao):
    print("{}". format(c), end= "-> ")
print("Acabou")

#i = int(input("inicio: "))
#f = int(input("fim: "))
#p = int(input("passo: "))
#for c in range(i,f+1,p):
#    print(c, end=" ")
