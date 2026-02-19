from random import randint

limite_intentos = 8

print(f"Pensaré en un número entre 0 y 100, y tienes {limite_intentos} intentos para adivinar cuál es.")

victoria = False
while not victoria:
    numero_random = randint(0, 100)

    intentos = 0

    while intentos < limite_intentos:
        intentos += 1
        numero = int(input(f"Intento {intentos}: Ingresa un número entre 0 y 100: "))
        if (numero < 0 or numero > 100):
            print("¡Debes ingresar un numero entre 0 y 100!")
        elif (numero < numero_random):
            print(f"Mi número es mayor que {numero}")
        elif (numero > numero_random):
            print(f"Mi número es menor que {numero}")
        elif (numero == numero_random):
            print(f"¡Así es!, pensé en el número {numero_random}")
            print(f"Te tomó {intentos} intentos adivinar.")
            victoria = True
            break
        if (intentos == limite_intentos):
            print(f"Se acabaron tus {limite_intentos} intentos :(")
            print("Vuelve a intentar!")
