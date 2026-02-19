mi_lista = ['a','b','c']
mi_lista2 = ['d','e','f']
mi_lista3 = mi_lista + mi_lista2
print(len(mi_lista))
print(mi_lista[0:2])
print(type(mi_lista))
print(mi_lista3)

mi_lista3[0] = "alfa"
print(mi_lista3)

mi_lista3.append('g')
print(mi_lista3)

mi_lista3.pop()
print(mi_lista3)
eliminado = mi_lista3.pop(0)
print(mi_lista3)
print(eliminado)

lista = ['g','o','b','m','c']
lista.sort()
print(lista)