class Animal:

    def __init__(self, edad, color):
        self.edad = edad
        self.color = color

    def nacer(self):
        print("Este animal ha nacido")

class Pajaro(Animal):

    def __init__(self, edad, color, altura_vuelo):
        super().__init__(edad, color)
        self.altura_vuelo = altura_vuelo

    def hablar(self):
        print("Pio")

    def volar(self, metros):
        print(f"El pajaro vuela {metros} metros")


piolin = Pajaro(2, 'amarillo',60)

piolin.nacer()

mi_animal = Animal(3, ' rojo')

class Padre:
    def hablar(self):
        print("hola")

class Madre:
    def reir(self):
        print("ja ja")

    def hablar(self):
        print("buen dia")

class Hijo(Padre, Madre):
    pass

class Nieto(Hijo):
    pass

mi_nieto = Nieto()

mi_nieto.hablar()

mi_nieto.reir()