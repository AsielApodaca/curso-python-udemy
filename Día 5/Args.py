def suma (*args):
    suma = 0
    for n in args:
        suma += n
    return suma

def sumaV2(*args):
    return sum(args)

print(suma(1,2,3,4,5,6))
print(sumaV2(1,2,3,4,5,6))