def devolver_letras_unicas(palabra):
    letras_usadas = list(set(palabra))
    letras_unicas = []
    for letra in letras_usadas:
        if palabra.count(letra) == 1:
            letras_unicas.append(letra)
    letras_unicas.sort()

    return letras_unicas

print(devolver_letras_unicas("aabdceefghi"))