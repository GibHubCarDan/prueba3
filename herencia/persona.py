class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def infoPersonal(self):
        return f"Nombre: {self.nombre}, Edad: {self.edad}"
