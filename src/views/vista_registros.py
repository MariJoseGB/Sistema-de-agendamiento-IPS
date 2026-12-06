import customtkinter as ctk
from tkinter import messagebox

from src.pacientes import leer_pacientes, crear_pacientes, actualizar_pacientes, eliminar_pacientes
# from src.terapeutas import leer_terapeutas, crear_terapeuta
# from src.especialidades import leer_especialidades, crear_especialidad


def construir_vista_registros(contenedor_padre, al_actualizar_datos=None):
    vista = ctk.CTkFrame(contenedor_padre, fg_color="#F8FAFC", corner_radius=0)
    vista.grid_columnconfigure((0, 1), weight=1)

    # DATOS EN MEMORIA / LECTURA INICIAL DE CSV
    # Reemplazaremos estas listas temporales por leer_pacientes(), leer_terapeutas(), etc.

    lista_pacientes = leer_pacientes()

    lista_terapeutas = [
        {"nombre": "Dra. Andrea Morales", "especialidad": "Fisioterapia"},
        {"nombre": "Lic. Daniel Rojas", "especialidad": "Fonoaudiología"},
        {"nombre": "Dra. Valentina Pérez", "especialidad": "Terapia Ocupacional"},
    ]
    lista_especialidades = [
        "Fisioterapia",
        "Fonoaudiología",
        "Terapia Ocupacional",
    ]

    # Estado para saber si estamos editando un registro existente (índice o None)
    estado_edicion = {
        "paciente": None,
        "terapeuta": None,
        "especialidad": None,
    }

    # Registro de pacientes y terapeutas
    registro_titulo = ctk.CTkLabel(vista, text="Registro de pacientes y terapeutas", font=("Arial", 16, "bold"), text_color="#1E293B")
    registro_titulo.grid(row=0, column=0, columnspan=2, sticky="w", padx=5, pady=(5, 14))

    # TARJETA IZQUIERDA: PACIENTES
    tarjeta_pacientes = ctk.CTkFrame(vista, fg_color="#FFFFFF", corner_radius=14, border_width=1, border_color="#E2E8F0")
    tarjeta_pacientes.grid(row=1, column=0, sticky="nsew", padx=(5, 10), pady=(0, 18))
    tarjeta_pacientes.grid_columnconfigure(0, weight=1)

    nuevo_paciente_titulo = ctk.CTkLabel(tarjeta_pacientes, text="Nuevo paciente", font=("Arial", 15, "bold"), text_color="#1E293B")
    nuevo_paciente_titulo.grid(row=0, column=0, sticky="w", padx=20, pady=(18, 0))

    subtitulo_paciente = ctk.CTkLabel(tarjeta_pacientes, text="Agrega un nuevo paciente al directorio de la IPS", font=("Arial", 12), text_color="#334155")
    subtitulo_paciente.grid(row=1, column=0, sticky="w", padx=20, pady=(0, 12))

    # CAMPO NOMBRE COMPLETO
    nombre_paciente = ctk.CTkLabel(tarjeta_pacientes, text="Nombre completo", font=("Arial", 12, "bold"), text_color="#334155")
    nombre_paciente.grid(row=2, column=0, sticky="w", padx=20)
    entry_nombre_pac = ctk.CTkEntry(tarjeta_pacientes, placeholder_text="Ej. Laura Martínez", height=36, border_color="#E2E8F0")
    entry_nombre_pac.grid(row=3, column=0, sticky="ew", padx=20, pady=(4, 10))

    # CAMPO CÓDIGO PACIENTE
    codigo_paciente = ctk.CTkLabel(tarjeta_pacientes, text="Código interno de paciente", font=("Arial", 12, "bold"), text_color="#334155")
    codigo_paciente.grid(row=4, column=0, sticky="w", padx=20)
    entry_codigo_pac = ctk.CTkEntry(tarjeta_pacientes, placeholder_text="Ej. PAC-003", height=36, border_color="#E2E8F0")
    entry_codigo_pac.grid(row=5, column=0, sticky="ew", padx=20, pady=(4, 10))

    # CAMPO EPS PACIENTE
    eps_paciente = ctk.CTkLabel(tarjeta_pacientes, text="EPS", font=("Arial", 12, "bold"), text_color="#334155")
    eps_paciente.grid(row=6, column=0, sticky="w", padx=20)
    entry_eps_pac = ctk.CTkEntry(tarjeta_pacientes, placeholder_text="Ej. EPS Salud", height=36, border_color="#E2E8F0")
    entry_eps_pac.grid(row=7, column=0, sticky="ew", padx=20, pady=(4, 14))

    # ESPACIO GUARDAR / ACTUALIZAR PACIENTE
    def guardar_paciente():
        nombre = entry_nombre_pac.get().strip()
        codigo = entry_codigo_pac.get().strip()
        eps = entry_eps_pac.get().strip()
        # estas lineas se encargan de capturar y limpiar lo que el usuario escribió

        if not nombre or not codigo or not eps:
            messagebox.showwarning("Campos incompletos", "Completa nombre, código interno y EPS del paciente.")
            return

        # Revisa si se había presionado "Editar" (guarda el índice del paciente o None)
        idx = estado_edicion["paciente"]

        if idx is not None:
            # MODO EDICIÓN: Actualiza un paciente ya existente
            indice = estado_edicion["paciente"]
            actualizar_pacientes(nombre, codigo, eps, indice)
            lista_pacientes[indice] = [nombre, codigo, eps]
            estado_edicion["paciente"] = None  # Sale del modo edición
            btn_registrar_pac.configure(text="+  Registrar paciente")  # Restaura el texto del botón
        else:
            # MODO REGISTRO NUEVO: Verifica que el código no esté repetido
            if any(p[1].lower() == codigo.lower() for p in lista_pacientes):
                messagebox.showwarning("Código duplicado", f"Ya existe un paciente con el código '{codigo}'.")
                return  # Detiene el guardado si el código ya existe

            crear_pacientes(nombre, codigo, eps)
            lista_pacientes.append([nombre, codigo, eps])  # Agrega el nuevo paciente

        # Limpia las tres cajas de texto después de guardar o editar
        entry_nombre_pac.delete(0, "end")
        entry_codigo_pac.delete(0, "end")
        entry_eps_pac.delete(0, "end")

        # Vuelve a dibujar la lista visual de pacientes con los datos actualizados
        renderizar_pacientes()

        # Si la ventana principal pasó una función para actualizar contadores, la ejecuta
        if al_actualizar_datos:
            al_actualizar_datos()

    btn_registrar_pac = ctk.CTkButton(
        tarjeta_pacientes,
        text="+  Registrar paciente",
        height=38,
        font=("Arial", 13, "bold"),
        fg_color="#35638E",
        hover_color="#284C6E",
        command=guardar_paciente,
    )
    btn_registrar_pac.grid(row=8, column=0, sticky="ew", padx=20, pady=(0, 16))

    # SEPARADOR SECCION PACIENTES REGISTRADOS
    pacientes_registrador = ctk.CTkFrame(tarjeta_pacientes, height=1, fg_color="#E2E8F0")
    pacientes_registrador.grid(row=9, column=0, sticky="ew", padx=20, pady=(0, 12))

    pacientes = ctk.CTkLabel(tarjeta_pacientes, text="PACIENTES REGISTRADOS", font=("Arial", 11, "bold"), text_color="#64748B")
    pacientes.grid(row=10, column=0, sticky="w", padx=20)

    buscar_pacientes = ctk.CTkLabel(tarjeta_pacientes, text="Buscar por nombre, código o EPS", font=("Arial", 12, "bold"), text_color="#334155")
    buscar_pacientes.grid(row=11, column=0, sticky="w", padx=20, pady=(6, 4))

    entry_buscar_pac = ctk.CTkEntry(tarjeta_pacientes, placeholder_text="Buscar...", height=34, border_color="#E2E8F0")
    entry_buscar_pac.grid(row=12, column=0, sticky="ew", padx=20, pady=(0, 10))

    lista_visual_pacientes = ctk.CTkFrame(tarjeta_pacientes, fg_color="transparent")
    lista_visual_pacientes.grid(row=13, column=0, sticky="ew", padx=20, pady=(0, 18))
    lista_visual_pacientes.grid_columnconfigure(0, weight=1)

    # Función que se ejecuta al hacer clic en el botón "Editar" de un paciente en la lista
    def editar_paciente_ui(indice):
        pac = lista_pacientes[indice]  # Obtiene el diccionario del paciente usando su posición (índice)
        entry_nombre_pac.delete(0, "end")  # Borra cualquier texto que haya en la caja de Nombre
        entry_nombre_pac.insert(0, pac[0])  # Escribe el nombre actual del paciente en la caja
        entry_codigo_pac.delete(0, "end")  # Borra cualquier texto que haya en la caja de Código
        entry_codigo_pac.insert(0, pac[1])  # Escribe el código actual del paciente en la caja
        entry_eps_pac.delete(0, "end")  # Borra cualquier texto que haya en la caja de EPS
        entry_eps_pac.insert(0, pac[2])  # Escribe la EPS actual del paciente en la caja
        estado_edicion["paciente"] = indice  # Guarda la posición del paciente para saber que estamos editando
        btn_registrar_pac.configure(text="Guardar cambios")  # Cambia el texto del botón principal

    # Función que se ejecuta al hacer clic en el botón "Eliminar" de un paciente
    def eliminar_paciente_ui(indice):
        pac = lista_pacientes[indice]  # Obtiene los datos del paciente que se quiere borrar
        # Muestra una ventana emergente pidiendo confirmación ("Sí" o "No")
        if messagebox.askyesno("Eliminar paciente", f"¿Seguro que deseas eliminar a {pac[0]}?"):
            # AQUÍ CONECTAREMOS: eliminar_paciente(pac['codigo']) en pacientes.csv
            eliminar_pacientes(lista_pacientes[indice])
            lista_pacientes.pop(indice)  # Elimina el paciente de la lista en memoria según su posición
            renderizar_pacientes()  # Vuelve a dibujar la lista visual para que desaparezca de la pantalla
            if al_actualizar_datos:  # Verifica si existe la función para actualizar contadores superiores
                al_actualizar_datos()  # Actualiza el número total de pacientes registrados

    # Función que filtra y dibuja en pantalla todas las filas de pacientes (*args acepta eventos de teclado)
    def renderizar_pacientes(*args):
        # Recorre todos los elementos visuales actuales dentro del contenedor y los borra para redibujar limpio
        for w in lista_visual_pacientes.winfo_children():
            w.destroy()

        # Lee lo que está escrito en el buscador, quita espacios y lo pasa a minúsculas
        filtro = entry_buscar_pac.get().strip().lower()

        # Crea una lista de tuplas (índice_original, diccionario_paciente) solo con los que coincidan con la búsqueda
        filtrados = [
            (i, p)
            for i, p in enumerate(lista_pacientes)  # enumerate entrega la posición real (i) y el paciente (p)
            if filtro in p[0].lower() or filtro in p[1].lower() or filtro in p[2].lower()
        ]

        # Si la lista filtrada quedó vacía, muestra un mensaje informativo y detiene la función
        if not filtrados:
            ctk.CTkLabel(
                lista_visual_pacientes, text="No se encontraron pacientes.", font=("Arial", 12), text_color="#64748B"
            ).pack(anchor="w", pady=8)
            return
        
        mostrados = filtrados[:3]
        
        # Recorre cada paciente filtrado junto con su índice real en lista_pacientes
        for idx_real, pac in mostrados:
            # Crea un marco contenedor horizontal para toda la fila de ese paciente
            fila = ctk.CTkFrame(lista_visual_pacientes, fg_color="transparent")
            fila.pack(fill="x", pady=4)  # Hace que la fila ocupe todo el ancho disponible
            fila.grid_columnconfigure(0, weight=1)  # Permite que la columna izquierda (textos) se expanda

            # Subcontenedor izquierdo para los textos (nombre arriba, código y EPS abajo)
            info = ctk.CTkFrame(fila, fg_color="transparent")
            info.grid(row=0, column=0, sticky="w")  # Lo alinea a la izquierda de la fila
            ctk.CTkLabel(info, text=pac[0], font=("Arial", 13, "bold"), text_color="#1E293B").pack(anchor="w")
            ctk.CTkLabel(info, text=f"{pac[1]} · {pac[2]}", font=("Arial", 11), text_color="#64748B").pack(anchor="w")

            # Subcontenedor derecho para los botones "Editar" y "Eliminar"
            acciones = ctk.CTkFrame(fila, fg_color="transparent")
            acciones.grid(row=0, column=1, sticky="e")  # Lo alinea al extremo derecho de la fila

            # Botón "Editar" de esta fila
            ctk.CTkButton(
                acciones,
                text="Editar",
                width=58,
                height=28,
                font=("Arial", 11),
                fg_color="#FFFFFF",
                text_color="#1E293B",
                border_width=1,
                border_color="#E2E8F0",
                hover_color="#F1F5F9",
                # i=idx_real "congela" el índice exacto de este paciente para cuando se haga clic
                command=lambda i=idx_real: editar_paciente_ui(i),
            ).pack(side="left", padx=(0, 6))  # Lo coloca a la izquierda dentro de 'acciones' con margen derecho

            # Botón "Eliminar" de esta fila
            ctk.CTkButton(
                acciones,
                text="Eliminar",
                width=64,
                height=28,
                font=("Arial", 11),
                fg_color="#FFFFFF",
                text_color="#DC2626",
                border_width=1,
                border_color="#E2E8F0",
                hover_color="#FEF2F2",
                # i=idx_real pasa el índice exacto de este paciente a la función de eliminar
                command=lambda i=idx_real: eliminar_paciente_ui(i),
            ).pack(side="left")  # Lo coloca justo al lado derecho del botón "Editar"

            # Dibuja una línea gris muy delgada (1px) debajo de cada fila como separador visual
            ctk.CTkFrame(lista_visual_pacientes, height=1, fg_color="#F1F5F9").pack(fill="x", pady=(6, 0))
            
        maximo = len(filtrados)
        
        if maximo > 3:
            existen_mas = ctk.CTkLabel(lista_visual_pacientes, text=f"+{maximo-3} usuarios", anchor="center", fg_color="transparent")
            existen_mas.pack(pady=5)

    # Conecta la caja de búsqueda para que cada vez que sueltes una tecla (<KeyRelease>) se filtre la lista
    entry_buscar_pac.bind("<KeyRelease>", renderizar_pacientes)

    # TARJETA 2 (DERECHA): NUEVO TERAPEUTA + TERAPEUTAS REGISTRADOS
    #aqui continua eli

    # [ESPACIO 5: CARGA INICIAL Y RETORNO DE LA VISTA]
    # sincronizar_combos_especialidad()
    renderizar_pacientes()
    # renderizar_terapeutas()
    # renderizar_especialidades()

    return vista