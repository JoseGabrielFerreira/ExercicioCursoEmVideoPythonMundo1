#Exercício 28 – Jogo da Adivinhação v.1.0

from random import randint
from time import sleep
computador = randint(0,5)
a = int(input('Adivinhe o numero entre 0 a 5:  '))
print('-=-'*20)
print('Processando...')
sleep(3)
if computador == a:
    print('Parabéns, você acertou!')
else:
    print('Que pena, você errou')