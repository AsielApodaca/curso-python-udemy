import os
from pathlib import Path

ruta = os.getcwd()
print(ruta)

os.chdir('/Users/asielapodaca/Documents/Courses/Python Udemy/Alternativo')
print(os.getcwd())

archivo = open('Otro_archivo.txt')
print(archivo.read())

os.makedirs('/Users/asielapodaca/Documents/Courses/Python Udemy/Alternativo/nuevo_directorio',0o777,True)

ruta = '/Users/asielapodaca/Documents/Courses/Python Udemy/Python/Día 6/prueba.txt'

print(os.path.basename(ruta))
print(os.path.dirname(ruta))
print(os.path.split(ruta))

#os.rmdir('/Users/asielapodaca/Documents/Courses/Python Udemy/Alternativo/nuevo_directorio') borrar directorio

otro_archivo = open('/Users/asielapodaca/Documents/Courses/Python Udemy/Alternativo/Otro_archivo.txt')

print(otro_archivo.read())

archivo.close()
otro_archivo.close()

#PATHLIB

carpeta = Path('/Users/asielapodaca/Documents/Courses/Python Udemy/Alternativo')
archivo = carpeta / 'Otro_archivo.txt'

# Otra opción
# carpeta = Path('/Users/asielapodaca/Documents/Courses/Python Udemy/Alternativo') / 'Otro_archivo.txt'
# mi_archivo = open(archivo)

mi_archivo = open(archivo)
print(mi_archivo.read())
