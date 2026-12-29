'''INTERROMPENDO REPETIÇÕES WHILE'''

'''Para você interrommper um laço é o comando BREAK sem o break o laço while vai rodar pra sempre'''
'''Para testar um numero você sempre tem que por um n=0 para que ele possa testar o numero n'''

'''EXEMPLO'''
'''n = 0 ''' #ISSO VAI FAZER COM QUE O NUMERO DIGITADO NO LAÇO WHILE FUNCIONE
   '''while n != 999:
        n = int(input("Digite um  nummero :"))'''
   # NESSE CASO O PROGRAMA SO PARA QUANDO O USUARIO DIGITAR 999

'''Para voce definir uma quantidade a ser digitada você usa um contador cont = 0'''

'''EXEMPLO'''
'''n = cont = 0''' # USAMOS O 'n' para o numero funcionar e o 'cont' para contar quantas repetições eu quero
'''while cont < 3: 
       n = int(input("Digite um numero :"))
       cont += 1''' # Assim ele vai pedir o numero 3 vezes ou quantas vezes o usuario determinar

'''Para somar usamos a variavel 's = 0' so que para nao somar o numero de parada (999) usamos o 
'WHILE TRUE' para que ele peça ao o usuario infinatas vezes e dentro de um if colocamos
o '999' e em baixo o 'BREAK' '''

'''EXEMPLO'''
'''n = s = 0
while true:''' # O 'TRUE' faz com que o codigo rode infinitamente
 '''n = int(input("Digite um numero :"))
    if n == 999:
        break 
    s += n''' # Usando o 'BREAK' nessa situação ele vai somar os numeros sem acrescentar o '999'








