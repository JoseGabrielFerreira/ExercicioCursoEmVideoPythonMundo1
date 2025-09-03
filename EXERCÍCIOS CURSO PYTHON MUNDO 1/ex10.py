#Exercício 10 – Conversor de Moedas

dinheiro = float(input('Quanto de dinheiro voce tem: '))
dolar = 3.27
conversao = float(dinheiro/dolar)
print('Você pode comprar {:.2f} dólares'.format(conversao))