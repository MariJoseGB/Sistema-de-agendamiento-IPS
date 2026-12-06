import os, csv

ruta = "./data/pacientes.csv"

def crear_pacientes(nombre, codigo, eps):
    with open(ruta, "a", encoding="utf-8") as archivo:
        archivo.write(f"{nombre},{codigo},{eps}\n")

def leer_pacientes():
    lista = []
    with open(ruta, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            nombre, codigo, eps = linea.strip().split(",")
            data = [nombre, codigo, eps]
            lista.append(data)
    return lista

def actualizar_pacientes(nombre, codigo, eps, indice):
    filas = []
    editado = False
    with open(ruta, "r", encoding="utf-8", newline="") as archivo:
        lector = csv.reader(archivo)
        for i, fila in enumerate(lector):
            if fila and i == indice:
                fila = [nombre, codigo, eps]
                editado = True
            elif not fila:
                continue
            filas.append(fila)
    if editado:
        with open(ruta, "w", encoding="utf-8", newline="") as archivo:
            escribir = csv.writer(archivo)
            escribir.writerows(filas)

def eliminar_pacientes(paciente_eliminado):
    filas = []
    eliminado = False
    with open(ruta, "r", encoding="utf-8", newline="") as archivo:
        lector = csv.reader(archivo)
        for fila in lector:
            if fila and fila[1] == paciente_eliminado[1]:
                eliminado = True
                continue
            elif not fila:
                continue
            filas.append(fila)
    if eliminado:
        with open(ruta, "w", encoding="utf-8", newline="") as archivo:
            escribir = csv.writer(archivo)
            escribir.writerows(filas)
