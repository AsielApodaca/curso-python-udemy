class Pajaro:

    alas = True

    def __init__(self, color, especie):
        self.color = color
        self.especie = especie

    def piar(self):
        print("Pio! Pio!, mi color es {}".format(self.color))

    def volar(self, metros):
        print(f"El pajaró voló {metros} metros")

piolin = Pajaro('amarillo', 'cajario')

piolin.piar()
piolin.volar(50)