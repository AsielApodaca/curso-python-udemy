from numeros import *

def inicio():
    print("*" * 5 + " Farmacia " + "*" * 5)

    menu = 'x'
    while not menu.isnumeric() or int(menu) not in range(1, 3):
        print("Elige una opción:")
        print('''
        [1] - Elegir turno
        [2] - Salir del sistema''')
        menu = input()
    return int(menu)

def elegir_area():
    areas = ["P","F","C"]
    area = 0
    while area not in areas:
        print("Elige una opción:")
        print('''
            [P] - Perfumería
            [F] - Farmacia
            [C] - Cosmetica''')
        area = input()
    return area

# generadores de turno
turnador_perfumeria = generador_turno("P")
turnador_farmacia = generador_turno("F")
turnador_cosmetica = generador_turno("C")

def obtener_turno(area):
    if area == "P":
        return mostrar_siguiente_turno(turnador_perfumeria)
    elif area == "F":
        return mostrar_siguiente_turno(turnador_farmacia)
    elif area == "C":
        return mostrar_siguiente_turno(turnador_cosmetica)

# menu
finalizar_programa = False

while not finalizar_programa:
    menu = inicio()

    if menu == 1:
        area = elegir_area()
        obtener_turno(area)
        pass
    elif menu == 2:
        finalizar_programa = True
        pass