import os, csv, re

ruta = "./data/terapeutas.csv"
# Formato de cada fila: id_ter,nombre_ter,id_esp   (ej. TER-001,Camila Rodríguez,ESP-001)


def _leer_filas():
    if not os.path.exists(ruta):
        return []
    with open(ruta, "r", encoding="utf-8", newline="") as archivo:
        return [fila for fila in csv.reader(archivo) if fila]


def _escribir_filas(filas):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, "w", encoding="utf-8", newline="") as archivo:
        csv.writer(archivo).writerows(filas)


def _siguiente_id(filas):
    numeros = [int(n) for fila in filas for n in re.findall(r"\d+", fila[0])[-1:]]
    return f"TER-{max(numeros, default=0) + 1:03d}"


def leer_terapeutas():
    return _leer_filas()          # [[id_ter, nombre_ter, id_esp], ...]


def crear_terapeuta(nombre, id_esp):
    filas = _leer_filas()
    id_ter = _siguiente_id(filas)
    filas.append([id_ter, nombre, id_esp])
    _escribir_filas(filas)
    return id_ter


def actualizar_terapeuta(nombre, id_esp, indice):
    filas = _leer_filas()
    if 0 <= indice < len(filas):
        filas[indice][1] = nombre
        filas[indice][2] = id_esp         # el id_ter no cambia
        _escribir_filas(filas)


def eliminar_terapeuta(indice):
    filas = _leer_filas()
    if 0 <= indice < len(filas):
        filas.pop(indice)
        _escribir_filas(filas)