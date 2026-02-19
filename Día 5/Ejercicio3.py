def ceros_consecutivos(*args):
    numero_anterior = None
    for arg in args:
        if numero_anterior == arg == 0:
            return True
        numero_anterior = arg
    return False

print(ceros_consecutivos(0,0,1,2,3,4))
print(ceros_consecutivos(0,1,2,0,3,0,4))
