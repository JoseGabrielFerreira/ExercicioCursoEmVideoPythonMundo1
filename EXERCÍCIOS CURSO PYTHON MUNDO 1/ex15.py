#Exercício 15 – Aluguel de Carros

km = float(input('Digite a quantidade de km que voce percorreu: '))
dias= int(input('Por quantos dias você alugou: '))
total = (dias * 60) + (km * 0.15)
print('Você tera que pagar {:.2f} reais'.format(total))