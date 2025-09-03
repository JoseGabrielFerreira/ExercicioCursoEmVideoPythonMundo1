#Exercício 34 – Aumentos múltiplos

s = float(input('Qual é o seu salário? '))
if s >= 1250:
    s1 = s * (10/100) + s
    print('Seu sálario passará a ser {} reais'.format(s1))
else:
    s2 = s * (15/100) + s
    print('Seu sálario passará a ser {} reais'.format(s2))