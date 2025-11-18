class Personas:
    def __init__(self, nombre =str, edad =int):
        self.nombre = nombre
        self.edad = edad
    
    def saludar(self):
        return f"Hola, mi nombre es {self.nombre} y tengo {self.edad} años."
    
class Adopatable(Personas):
    def __init__(self, nombre =str, edad =int, tiene_mascota =False):
        super().__init__(nombre, edad)
        self.tiene_mascota = tiene_mascota
    mascotas_adoptadas = []
    def adoptar_mascota(self, mascota):
        if not self.tiene_mascota:
            self.mascotas_adoptadas.append(mascota)
            self.tiene_mascota = True
            return f"{self.nombre} ha adoptado a {mascota.nombre}."
        else:
            return f"{self.nombre} ya tiene una mascota."

