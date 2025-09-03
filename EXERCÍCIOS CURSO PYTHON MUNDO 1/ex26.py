#Exercício 26 – Primeira e última ocorrência de uma string

palavra = str (input('Digite uma palavra: ')).upper().strip()
contador = palavra.count('A')
pm = palavra.find('A')+1
u = palavra.rfind('A')+1
print('A letra a apareceu {} vezes no texto, a Primeira vez foi {} e a última {}'.format(contador,pm,u))