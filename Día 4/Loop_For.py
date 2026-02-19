lista = ['a','b','c']

for letra in lista:
    numero_letra = lista.index(letra) + 1
    print(f"Letra No.{numero_letra}: {letra}")

nombres = ['pablo','laura','fede','luis','julia']

for nombre in nombres:
    if nombre.startswith('l'):
        print(nombre)

numeros = [1,2,3,4,5,]

mi_valor = 0

for numero in numeros:
    mi_valor += numero

print(mi_valor)

palabra = 'Python'

for letra in palabra:
    print(letra)

for a, b in [[1,2],[2,3]]:
    print(a)
    print(b)

dic = {'clave1': 'a','clave2': 'b'}
for item in dic.values():
    print(item)