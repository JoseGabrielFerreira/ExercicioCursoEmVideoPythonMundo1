#Exercício 31 – Custo da Viagem

d = int(input('Qual foi sua distância da viagem em km ?  '))
if d <= 200:
    print('Você tera que pagar {} reais '.format(d*0.50))
else:
    print(('Você tera que paga {} reais'.format(d*0.45)))