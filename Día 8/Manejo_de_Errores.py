def suma():
    n1 = int(input("Ingrese un primer numero: "))
    n2 = int(input("Ingrese un segundo numero: "))
    print(n1 + n2)
    print("Gracias por sumar")

try:
    suma()
except TypeError:
    print("Estas intentando concatenar tipos distintos")
except ValueError:
    print("Ese no es un numero")
else:
    print("Hiciste todo bien")
finally:
    print("Eso fue todo")

