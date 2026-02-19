mi_archivo = open('Prueba.txt')
mi_archivo2 = open('Prueba.txt')
mi_archivo3 = open('Prueba.txt')
mi_archivo4 = open('Prueba.txt')


print(mi_archivo.read())

print(mi_archivo2.readline())
print(mi_archivo2.readline())
print(mi_archivo2.readline())

for l in mi_archivo3:
    print(l)

print(mi_archivo4.readlines())

mi_archivo.close()
mi_archivo2.close()
mi_archivo3.close()
mi_archivo4.close()
