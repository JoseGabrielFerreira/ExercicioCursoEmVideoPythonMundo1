#Exercício 35 – Analisando Triângulo v1.0

n1 = float(input('Digite o valor do primeiro comprimento: '))
n2 = float(input('Digite o valor do segundo comprimento: '))
n3 = float(input('Digite o valor do terceiro comprimento: '))
if n1 < n2 + n3 and n2 < n1 + n3 and n3 < n1 + n2:
    print('Pode formar uma reta')
else:
    print('Não pode formar uma reta')