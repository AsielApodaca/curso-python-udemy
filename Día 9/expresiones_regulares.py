import re

# texto = "Si necesitas ayuda llama al (658)-598-9977 las 24 horas al día"
#
# patron = 'ayuda'
#
# busqueda = re.search(patron, texto)
# print(busqueda.span())
#
# busqueda = re.findall(patron, texto)
# print(len(busqueda))
#
# for hallazgo in re.finditer(patron, texto):
#     print(hallazgo.span())

texto = "Llama al 564-525-6588 ya mismo"

patron = re.compile(r'(\d{3})-(\d{3})-(\d{4})')

resultado = re.search(patron, texto)

print(resultado.group(1))
print(resultado.group(2))
print(resultado.group(3))

mas_texto = "Abrimos los lunes y miercoles"

buscar = re.search(r'lunes|martes', mas_texto)

print(buscar)