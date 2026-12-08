# Sistema de Agendamiento — IPS Rehabilitación

Aplicación de escritorio hecha en **Python** con **CustomTkinter** para organizar y controlar las citas de una IPS de rehabilitación. Permite registrar pacientes, terapeutas y especialidades, agendar sesiones sin que se crucen los horarios y revisar el cronograma de cada paciente.

Toda la información se guarda en archivos **CSV** dentro de la carpeta `data/`, así que no necesita internet ni instalar bases de datos externas.

## Cómo ejecutar el proyecto

1. **Clonar el repositorio y entrar a la carpeta:**
   ```bash
   git clone [https://github.com/MariJoseGB/Sistema-de-agendamiento-IPS.git](https://github.com/MariJoseGB/Sistema-de-agendamiento-IPS.git)
   cd "IPS REHABILITACION"
   ```
2. **Crear y activar el entorno virtual (en Windows PowerShell):**
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
3. **Instalar las librerías necesarias:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Abrir la aplicación:**
   ```bash
   python main.py
   ```

## Estructura de carpetas

```text
IPS REHABILITACION/
├── data/                              # Archivos donde se guardan los datos
│   ├── citas.csv                      # Citas agendadas
│   ├── especialidades.csv             # Lista de especialidades
│   ├── pacientes.csv                  # Datos de los pacientes
│   └── terapeutas.csv                 # Datos de los terapeutas
├── src/                               # Código fuente del programa
│   ├── views/                         # Pantallas de la interfaz gráfica
│   │   ├── vista_agendar.py           # Pantalla para agendar una cita
│   │   ├── vista_cronograma.py        # Pantalla para ver las citas de un paciente
│   │   ├── vista_registros.py         # Pantalla para registrar pacientes, terapeutas y especialidades
│   │   └── vista_ventana_principal.py # Ventana principal con el menú lateral
│   ├── __init__.py                    # Indica que src es un paquete de Python
│   ├── agenda.py                      # Funciones para crear, validar y consultar citas
│   ├── especialidades.py              # Funciones para guardar y leer especialidades
│   ├── pacientes.py                   # Funciones para guardar, buscar y editar pacientes
│   └── terapeutas.py                  # Funciones para guardar y leer terapeutas
├── .gitignore                         # Archivos que Git ignora (como venv y __pycache__)
├── main.py                            # Archivo principal que arranca el programa
├── README.md                          # Información del proyecto
└── requirements.txt                   # Librerías que usa el proyecto
```

## ¿Qué hace cada sección?

| Sección | Descripción | Archivos principales |
| :--- | :--- | :--- |
| **Agendar cita** | Permite elegir un paciente, una especialidad, un terapeuta, la fecha y la hora. Revisa que el horario esté libre antes de guardar la cita. | `vista_agendar.py`, `agenda.py` |
| **Cronograma** | Permite buscar un paciente y ver todas las citas que tiene programadas, cumplidas o canceladas. | `vista_cronograma.py`, `agenda.py` |
| **Registros** | Sirve para agregar, consultar y gestionar **pacientes**, **terapeutas** y **especialidades** en la IPS. | `vista_registros.py`, `pacientes.py`, `terapeutas.py`, `especialidades.py` |

## Cómo se conectan los datos

* Cuando agregas un **paciente**, **terapeuta** o **especialidad** en la sección de **Registros**, aparece disponible de inmediato en las listas desplegables de **Agendar cita**.
* Cuando guardas una cita en **Agendar cita**, se escribe automáticamente en `data/citas.csv` y se puede consultar al instante en **Cronograma**.

## Funcionalidades implementadas

* [x] Menú principal y navegación entre pantallas
* [x] Agendamiento de citas con validación de horarios
* [x] Consulta de cronograma y búsqueda por paciente
* [x] Registro, búsqueda y gestión de pacientes
* [x] Registro y gestión de terapeutas y especialidades
* [x] Guardado automático en archivos CSV

## Ramas del equipo en GitHub

* **`main`:** versión final y estable del proyecto.
* **`dev`:** rama de integración donde se probaron los cambios antes de pasarlos a `main`.
* **`majo`:** vistas de **Ventana principal**, **Agendar** y documentación.
* **`hermis`:** vistas de **Cronograma**, funciones de guardado y lectura de datos.
* **`Rama_Eli`:** vista de **Registros**, buscador y navegación.

## Autores

* **María José Guarín Barona** — 2669380
* **Hermis Julian Arias Gallego** — 2669089
* **Elizabeth Borja Burbano** — 2669323

---
*Proyecto académico de primer semestre — Tecnología en Desarrollo de Software, Universidad del Valle.*
