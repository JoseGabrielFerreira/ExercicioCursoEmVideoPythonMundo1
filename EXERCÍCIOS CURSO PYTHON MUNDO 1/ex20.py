#Exercício 20 – Sorteando uma ordem na lista

import random
a1 = input('Digite o nome do aluno: ')
a2 = input('Digite o nome do aluno: ')
a3 = input('Digite o nome do aluno: ')
a4 = input('Digite o nome do aluno: ')
lista_alunos = [a1, a2, a3, a4]
random.shuffle(lista_alunos)
print('A ordem é',lista_alunos)