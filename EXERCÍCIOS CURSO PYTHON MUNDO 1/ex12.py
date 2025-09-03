#Exercício 12 – Calculando Descontos

preço = float(input('Preço sem desconto: '))
desconto = float(preço/100*5)
valor = float(preço-desconto)
print('{}reais com desconto de 5% é igual a {} reais'.format(preço,valor))