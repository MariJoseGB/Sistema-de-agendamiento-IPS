import os

ruta = "./data/pacientes.csv"

def leer_pacientes():
    lista = []
    with open(ruta, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            nombre, codigo, eps = linea.strip().split(",")
            data = [nombre, codigo, eps]
            lista.append(data)
    return lista
