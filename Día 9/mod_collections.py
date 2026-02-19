from collections import Counter, defaultdict, namedtuple
# Counter
numeros = [8,6,9,5,4,5,5,5,8,7,4,5,4,4]
print(Counter(numeros))
print(Counter('missisippi'))

frase = 'al pan pan y al vino vino'
print(Counter(frase))

serie = Counter([1,1,1,1,1,1,2,2,2,2,2,3,3,3,3,3,4])
print(serie.most_common())
print(serie.most_common(1))

print(list(serie))

# defaultdict

mi_dic = {'uno':'verde','dos':'azul','tres':'rojo'}
try:
    print(mi_dic['cuatro'])
except:
    print("No existe esa llave")

mi_dic = defaultdict(lambda: 'nada')
mi_dic['uno'] = 'verde'
print(mi_dic['dos'])

# namedtuple

Persona = namedtuple('Persona',['nombre','altura','peso'])
ariel = Persona('Ariel', 1.76, 79)

print(ariel.altura)
print(ariel[2])