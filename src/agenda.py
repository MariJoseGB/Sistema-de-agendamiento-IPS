import os, csv

ruta = "./data/citas.csv"

def crear_citas(id_cita, paciente, eps, especialidad, terapeuta, fecha, hora):
    with open(ruta, "a", encoding="utf-8") as archivo:
        archivo.write(f"{id_cita},{paciente},{eps},{especialidad},{terapeuta},{fecha},{hora}\n")
        
def leer_citas():
    lista = []
    with open(ruta, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            id_cita, paciente, eps, especialidad, terapeuta, fecha, hora = linea.strip().split(",")
            lista.append([id_cita, paciente, eps, especialidad, terapeuta, fecha, hora])
    return lista

def actualizar_citas(id_cita, datos):
    filas = []
    modificado = False
    with open(ruta, "r", encoding="utf-8", newline="") as archivo:
        lector = csv.reader(archivo)
        for fila in lector:
            if fila and fila[0] == id_cita:
                fila = [fila[0]] + datos
                modificado = True
            filas.append(fila)
    if modificado:
        with open(ruta, "w", encoding="utf-8", newline="") as archivo:
            escribir = csv.writer(archivo)
            escribir.writerows(filas)

def actualizar_nombre_paciente(nombre_actual, nombre_nuevo):
    filas = []
    modificado = False
    with open(ruta, "r", encoding="utf-8", newline="") as archivo:
        lector = csv.reader(archivo)
        for fila in lector:
            if fila and fila[1] == nombre_actual:
                fila[1] = nombre_nuevo
                modificado = True
            filas.append(fila)
    if modificado:
        with open(ruta, "w", encoding="utf-8", newline="") as archivo:
            escribir = csv.writer(archivo)
            escribir.writerows(filas)