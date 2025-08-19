class Gato:
    def hablar(self): return "El gato dice: Miau"


class Perro:
    def hablar(self): return "El perro dice: Guau"


animales = [Gato(), Perro()]
for animal in animales:
    print(animal.hablar())
