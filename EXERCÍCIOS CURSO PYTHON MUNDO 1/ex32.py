#Exercício 32 – Ano Bissexto

a = int(input('Digite um ano: '))
if a%4 == 0 and a%100 !=0 or a%400 == 0:
    print('É um ano bissexto!')
else:
    print('Não é um ano bissexto')