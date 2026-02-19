def mi_funcion():
    lista = []
    for x in range(1,5):
        lista.append(x)
    return lista

def mi_generador():
    for x in range(1,5):
        yield x * 10

print(mi_funcion())
print(mi_generador())

g = mi_generador()

print(next(g))
print(next(g))
print(next(g))
print(next(g))

def otro_generador():
    x = 1
    yield x

    x += 1
    yield x

    x += 1
    yield x

g = otro_generador()
print(next(g))
print(next(g))
print(next(g))