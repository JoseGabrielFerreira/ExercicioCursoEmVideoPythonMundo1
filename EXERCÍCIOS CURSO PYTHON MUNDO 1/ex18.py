#Exercício 18 – Seno, Cosseno e Tangente

import math
a = int(input('Digite um angulo: '))
rad = math.radians(a)
sen = math.sin(rad)
co = math.cos(rad)
tan = math.tan(rad)
print('O seno de {} é igual á : {}, seu cosseno é {} e sua tangente é {} '.format(a,sen,co,tan))