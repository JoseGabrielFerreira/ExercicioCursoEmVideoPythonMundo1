#Exercício 24 – Verificando as primeiras letras de um texto

cidade = str(input('Digite o nome da sua cidade: ')).strip()
a = cidade.upper()
b = a.find('SANTO') in [0]
print(b)