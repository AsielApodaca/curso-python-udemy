def devolver_distintos(num1, num2, num3):
    numeros = [num1, num2, num3]
    numeros.sort()
    suma = sum(numeros)

    if suma > 15:
        return numeros[2]
    elif suma < 10:
        return numeros[0]
    return numeros[1]

print(devolver_distintos(3,2,7))