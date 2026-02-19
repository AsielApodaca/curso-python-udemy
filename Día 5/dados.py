from random import randint


def lanzar_dados():
    return randint(1, 6), randint(1, 6)


def evaluar_jugada(dado1, dado2):
    suma_dados = dado1 + dado2
    mensaje = (f"La suma de tus dados es {suma_dados}. ")

    if suma_dados <= 6:
        return mensaje + "Lamentable"
    elif 10 > suma_dados > 6:
        return mensaje + "Tienes buenas chances"
    elif suma_dados >= 10:
        return mensaje + "Parece una jugada ganadora"

dado1, dado2 = lanzar_dados()
print(evaluar_jugada(dado1, dado2))