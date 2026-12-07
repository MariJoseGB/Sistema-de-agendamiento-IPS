import os, csv, re

ruta = "./data/especialidades.csv"
# Formato de cada fila: id_esp,especialidad   (ej. ESP-001,Fisioterapia)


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
    """ESP-001, ESP-002... toma el mayor número existente y suma 1."""
    numeros = [int(n) for fila in filas for n in re.findall(r"\d+", fila[0])[-1:]]
    return f"ESP-{max(numeros, default=0) + 1:03d}"


def leer_especialidades():
    return _leer_filas()          # [[id_esp, especialidad], ...]


def obtener_id_especialidad(nombre):
    """Devuelve el id de una especialidad a partir de su nombre (o None)."""
    for id_esp, especialidad in _leer_filas():
        if especialidad == nombre:
            return id_esp
    return None


def crear_especialidad(nombre):
    filas = _leer_filas()
    id_esp = _siguiente_id(filas)
    filas.append([id_esp, nombre])
    _escribir_filas(filas)
    return id_esp


def actualizar_especialidad(nombre, indice):
    filas = _leer_filas()
    if 0 <= indice < len(filas):
        filas[indice][1] = nombre         # el id no cambia, por eso los terapeutas siguen ligados
        _escribir_filas(filas)


def eliminar_especialidad(indice):
    filas = _leer_filas()
    if 0 <= indice < len(filas):
        filas.pop(indice)
        _escribir_filas(filas)