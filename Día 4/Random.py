from random import *

aleatorio = randint(1, 10)
print(aleatorio)

aleatorio = round(uniform(1,5), 1)

print(aleatorio)

print(random())

colores = ['azul', 'verde', 'amarillo', 'rojo', 'azul']
print(choice(colores))

numeros = list(range(5, 51, 5))

shuffle(numeros)

print(numeros)