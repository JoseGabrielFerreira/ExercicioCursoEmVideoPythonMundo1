#Exercício 27 – Primeiro e último nome de uma pessoa

nome = str(input('Digite seu nome completo:  ')).strip().split()
primeiro_nome = nome[0]
ultimo_nome = nome[len(nome)-1]
print('Seu primeiro nome é {} e seu ultimo nome é {}'.format(primeiro_nome,ultimo_nome))