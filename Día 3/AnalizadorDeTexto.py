from os.path import split

print("Analizador de texto")

texto = input("Introduzca un texto: ")
palabras = texto.split(" ")
texto.lower()

print("Ingresa 3 letras distintas: ")
letras = [
    input("Primera letra: "),
    input("Segunda letra: "),
    input("Tercera letra: ")
]

print(f"En el texto aparecen las letras \"{letras[0]}\" {texto.count(letras[0])} veces,"
      f"\"{letras[1]}\" {texto.count(letras[1])} veces "
      f"y \"{letras[2]}\" {texto.count(letras[2])} veces.")

respuesta = {
    True: "si",
    False: "no",
}

print(f"En el texto hay {len(palabras)} palabras.")
print(f"La primera letra del texto es \"{texto[0]}\" y la última es \"{texto[-1]}\".")
print(f"Las palabras en inverso son: {" ".join(palabras[::-1])}")

print(f"La palabra \"Python\" {respuesta[("python" in texto)]} se encuentra en el texto.")
