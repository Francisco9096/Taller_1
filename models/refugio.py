# models/refugio.py
from models.mascotas import Mascota

class Refugio:
    def __init__(self):
        self.__mascotas = []

    def registrar_mascota(self, nombre):
        nueva = Mascota(nombre)
        self.__mascotas.append(nueva)

    def listar_disponibles(self):
        return [m for m in self.__mascotas if not m.adoptada]

    def asignar_adopcion(self, nombre_mascota, adoptante):
        for mascota in self.__mascotas:
            if mascota.nombre == nombre_mascota:
                if mascota.adoptada:
                    print(f"⚠️ La mascota '{nombre_mascota}' ya fue adoptada.")
                    return
                mascota.adoptada = True
                mascota.adoptante = adoptante
                print(f" '{nombre_mascota}' fue adoptada por {adoptante}.")
                return
        print(f" No se encontró la mascota '{nombre_mascota}'.")