import os

ruta = "./data/terapeutas.csv"

def leer_terapeutas():
    lista = []
    with open(ruta, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            id_ter, nombre_ter, id_esp = linea.strip().split(",")
            lista.append([id_ter, nombre_ter, id_esp])
    return lista