#CRIE UM PROGRAMA QUE LEIA DUAS NOTAS DE UM ALUNO E CALCULE SUA MEDIA
#MOSTRANDO UMA MENSAGEM NO FINAL, DE ACORDO COM SUA MEDIA ATINGIDA
#MEDIA ABAIXO DE 5.0: REPROVADO
#MEDIA ENTRE 5.0 E 6.9: RECUPERAÇÃO
#MEDIA 7.0 OU SUPERIOR: APROVADO

n1=float(input("Digite a primeira nota"))
n2=float(input("Digite a segunda nota"))
media=(n1+n2)/2
if media >= 7:
    print('A sua media foi de {} com isso você esta \033[1;4;32m APROVADO \033[m'.format(media))
elif media >= 5.0 and media <= 6.9:
    print('A sua media foi de {} com isso você esta de \33[1;4;33m RECUPERAÇÃO \033[m'.format(media))
else:
    media <5.0
    print("A sua media foi de {} com isso você esta \33[1;4;31m REPROVADO \033[m".format(media))

