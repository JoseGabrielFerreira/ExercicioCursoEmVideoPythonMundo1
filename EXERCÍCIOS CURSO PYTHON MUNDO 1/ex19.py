#Exercício 19 – Sorteando um item na lista

import random
a1 = input('Digite o nome do aluno: ')
a2 = input('Digite o nome do aluno: ')
a3 = input('Digite o nome do aluno: ')
a4 = input('Digite o nome do aluno: ')
lista_alunos = [a1, a2, a3, a4]
s = random.choice(lista_alunos)
print('O aluno escolhido é', s)