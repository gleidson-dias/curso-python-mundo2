#REFAÇA O EX035 DOS TRIANGULOS, ACRESCENTANDO O RECURSO DE MOSTRAR QUE TIPO DE TRIANGULO SERA FORMADO
#EQUILATERO: TODOS OS LADOS IGUAIS
#ISOSCELES: DOIS LADOS IGUAIS
#ESCALENO: TODOS OS LADOS DIFERENTES

r1 = int(input("Digite o primeiro segmento:"))
r2 = int(input("Digite o segundo segmento:"))
r3 = int(input("Digite o terceiro segmento:"))
if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 + r2:
    print("Os segmentos acima PODEM FORMAR triangulo", end=' ')
    if r1 == r2 == r3:
        print("EQUILATERO")
    elif r1!= r2!= r3!= r1:
        print("ESCALENO")
    else:
        print("ISOSCELES")
else:
    print("Os segmentos acima NAO PODEM FORMAR triangulo")
