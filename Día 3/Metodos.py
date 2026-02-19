texto = "Este es el texto de Federico"

print(texto.upper())
print(texto.lower())
print(texto[2].upper())
print(texto.split(" "))

a = "Aprender"
b = "Python"
c = "es"
d = "genial"
e = " ".join([a,b,c,d])
print(e)

print(texto.find("s"))
print(texto.find("ñ"))

print(texto.replace("Federico","todos"))