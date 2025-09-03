#Exercício 23 – Separando dígitos de um número

n = input('Digite um número entre 0 e 9999: ')
n = n.zfill(4)
milhar = n[0]
centena = n[1]
dezena = n[2]
unidade = n[3]
print('Milhar: {}, Centena: {}, Dezena: {}, Unidade: {}'.format(milhar, centena, dezena, unidade))