#Exercício 25 – Procurando uma string dentro de outra

nome = str(input('DIGITE SEU NOME: ')).strip()
a = nome.upper()
b = 'SILVA' in a.split()
print(b)