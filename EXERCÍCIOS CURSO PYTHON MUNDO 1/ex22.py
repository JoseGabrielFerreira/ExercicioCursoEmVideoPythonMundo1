#Exercício 22 – Analisador de Textos

nome = str(input('Digite seu nome completo:')).strip()
nm = str(nome.upper())
nmn = str(nome.lower())
contador = len(nome) - nome.count(' ')
print('Seu nome em Maiúsculo é: {} '.format(nm))
print('Seu nome em Minúsculo é: {} '.format(nmn))
print('Seu nome Possui {} letras: '.format(contador))
print('Seu primeiro nome Possui {} letras: '.format(nome.find(' ')))