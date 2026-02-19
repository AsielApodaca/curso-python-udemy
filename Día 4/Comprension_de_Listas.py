palabra = 'python'

lista = [letra for letra in palabra]

print(lista)

print([n/2 for n in range(0,21)])

print([n/2 for n in range(0,21) if n * 2 > 10])

pies = [10, 20, 30, 40, 50]
metros = [p * 3.281 for p in pies]
print(metros)