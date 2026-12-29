# CRIE UM PROGRAMA QUE LEIA UMA FRASE QUALQUER E DIGA SE ELA É UM PALINDROMO,
# DESCONSIDERANDO OS ESPAÇOS:
frase = str(input("Digite uma frase:")).strip().upper()
palavras = frase.split()
junto = "" . join(palavras)
inverso = ""
for letra in range(len(junto)-1, -1, -1):
    inverso += junto[letra]
if inverso == junto:
    print("Temos um palindromo")
else:
    print("A frase digitada nao e um palindromo")




#frase = str(input("Digite uma frase: ")) .strip() .upper()
#frase = frase.replace(" ", "")
#inverso = frase[:: -1]
#if frase[::-1] == inverso:
#    print("É um palindromo")
#else:
#    print("Não é um palindromo")