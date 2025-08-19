from persona import Persona


class Estudiante(Persona):
    def __init__(self, nombre, edad, carrera):
        super().__init__(nombre, edad)
        self.carrera = carrera

    def infoCompleta(self):
        return f"{super().infoPersonal()}, Carrera: {self.carrera}"


e1 = Estudiante("Ana", 22, "Ingeniería")
print(e1.infoCompleta())
