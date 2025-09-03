#Exercício 29 – Radar eletrônico

v = int(input('Qual foi a sua velocidade: '))
a = (v-80)*7
if v >80:
    print('Você foi multado e terá que pagar multa de {} reais'.format(a))
print('Tenha um bom dia')