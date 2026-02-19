from random import choice

palabras = ['tortuga','escuela','academia','pepino','lonchera','computadora']

print("Juego del ahorcado")



def pedir_letra():
    letra = input("Ingrese una letra: ")
    return letra

def buscar_posiciones_de_letra_en_palabra(letra, palabra):
    indeces = []
    for indice, caracter in enumerate(palabra):
        if caracter == letra:
            indeces.append(indice)
    return indeces

def validar_letra_en_ahorcado(letra, ahorcado):
    encontrado = letra in ahorcado
    if encontrado:
        print("Esta letra ya esta!")
    return encontrado

def agregar_letra_a_ahorcado(letra, ahorcado, indices_letra):
    for indice in indices_letra:
        ahorcado = ahorcado[:indice] + letra + ahorcado[indice+1:]
    return ahorcado

def verificar_victoria(ahorcado):
    return not ("_" in ahorcado)

victoria = False
while not victoria:
    vidas = 6
    palabra = choice(palabras)
    ahorcado = "_" * len(palabra)

    while vidas > 0:
        print(f"Tienes {vidas} vidas.")
        print(ahorcado)
        letra = pedir_letra()
        if validar_letra_en_ahorcado(letra, ahorcado):
            vidas -= 1
            continue
        indices_letra = buscar_posiciones_de_letra_en_palabra(letra, palabra)
        if len(indices_letra) == 0:
            print("No está esta letra")
            vidas -= 1
            continue
        else:
            ahorcado = agregar_letra_a_ahorcado(letra, ahorcado, indices_letra)
        if verificar_victoria(ahorcado):
            print("Victoria")
            print("El palabra es: ", palabra)
            victoria = True
            break
    if victoria:
        break
    else:
        print("Se te agotaron las vidas, vuelve a empezar!")