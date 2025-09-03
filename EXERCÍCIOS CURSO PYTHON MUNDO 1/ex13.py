#Exercício 13 – Reajuste Salarial

salário = float(input('Digite seu sálario atual: '))
aumento = float(salário * 15/100)
total = float(salário+aumento)
print('O seu sálario atual com 15% de aumento passará a ser de {:.2f} reais'.format(total))