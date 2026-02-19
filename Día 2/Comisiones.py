print("Cálculo de comisiones")

nombre = input("Ingresa tu nombre: ")
venta = float(input("Ingresa tu total de ventas del mes: "))

comision = round(venta * 13/100, 2)

print(f"Hola {nombre}, tu comisión de este més es: {comision}$.")