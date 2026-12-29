# FAÇA UM PROGRAMA QUE LEIA UM NUMERO INTEIRO E DIGA SE ELE É OU NAO,
# UM NUMERO PRIMEIRO.

num = int(input("Digite um numero: "))
total = 0
for c in range(1, num + 1):
    if num % c == 0:
        print("\033[33m", end=" ")
        total +=1
    else:
        print("\033[31m", end=" ")
    print("{}". format(c), end=" ")
print("\n\033[mO numero {} foi divisivel {} vezes".format(num,total))
if total == 2:
    print("E por isso ele é PRIMO")
else:
    print("E por isso ele nao é PRIMO")



#num=int(input("Digite um numero inteiro:"))
#if num % 1 == num and num % num == 1:
#    print(f"O numero {num} é sim um numero inteiro")

#num = int(input("Digite um numero inteiro:"))

#divisores = 0

#for i in range(2, num):
#    if num % i == 0:
 #       divisores += 1

#if divisores == 0:
#    print(f"O número {num} é primo")
#else:
#    print(f"O número {num} não é primo")
