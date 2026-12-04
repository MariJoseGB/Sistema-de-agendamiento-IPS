import os

ruta = "./data/especialidades.csv"

def leer_especialidades():
    lista = []
    with open(ruta, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            id_esp, especialidad = linea.strip().split(",")
            lista.append([id_esp, especialidad])
    return lista