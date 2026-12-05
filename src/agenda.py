<<<<<<< HEAD
=======
import os

ruta = "./data/citas.csv"

def crear_citas(paciente, eps, especialidad, terapeuta, fecha, hora):
    with open(ruta, "a", encoding="utf-8") as archivo:
        archivo.write(f"{paciente},{eps},{especialidad},{terapeuta},{fecha},{hora}\n")
        
def leer_citas():
    lista = []
    with open(ruta, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            paciente, eps, especialidad, terapeuta, fecha, hora = linea.strip().split(",")
            lista.append([paciente, eps, especialidad, terapeuta, fecha, hora])
    return lista
>>>>>>> origin/hermis
