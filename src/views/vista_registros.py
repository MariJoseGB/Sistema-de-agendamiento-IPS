import customtkinter as ctk
from tkinter import messagebox

from src.pacientes import leer_pacientes, crear_pacientes, actualizar_pacientes, eliminar_pacientes
from src.agenda import leer_citas, actualizar_nombre_paciente
from src.terapeutas import leer_terapeutas, crear_terapeuta, actualizar_terapeuta, eliminar_terapeuta
from src.especialidades import leer_especialidades, crear_especialidad, actualizar_especialidad, eliminar_especialidad, obtener_id_especialidad


def construir_vista_registros(contenedor_padre, al_actualizar_datos=None):
    vista = ctk.CTkFrame(contenedor_padre, fg_color="#F8FAFC", corner_radius=0)
    vista.grid_columnconfigure((0, 1), weight=1)


    # Reemplacé los datos en memoria
    lista_pacientes = leer_pacientes()
    lista_especialidades = []   # solo nombres, en el mismo orden del CSV
    lista_terapeutas = []       # [{"nombre": ..., "especialidad": nombre}], mismo orden del CSV

    def recargar_especialidades():
        lista_especialidades[:] = [fila[1] for fila in leer_especialidades()]

    def recargar_terapeutas():
        nombres = {fila[0]: fila[1] for fila in leer_especialidades()}   # id_esp -> nombre
        lista_terapeutas[:] = [
            {"nombre": fila[1], "especialidad": nombres.get(fila[2], "Sin especialidad")}
            for fila in leer_terapeutas()
        ]

    recargar_especialidades()
    recargar_terapeutas()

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
            nombre_actual = lista_pacientes[indice][0]
            citas_paciente = [cita for cita in leer_citas() if cita[1] == nombre_actual]
            if nombre_actual != nombre and citas_paciente:
                confirmar = messagebox.askyesno(
                    "Paciente con citas agendadas",
                    f"{nombre_actual} tiene {len(citas_paciente)} citas agendadas. "
                    "¿Deseas cambiar el nombre y actualizarlo también en sus citas?",
                )
                if not confirmar:
                    return

                actualizar_nombre_paciente(nombre_actual, nombre)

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
        citas_paciente = [cita for cita in leer_citas() if cita[1] == pac[0]]
        if citas_paciente:
            messagebox.showwarning(
                "Paciente con citas agendadas",
                f"No se puede eliminar a {pac[0]} porque tiene {len(citas_paciente)} citas agendadas.",
            )
            return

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



    AZUL = "#17699C"
    AZUL_HOVER = "#125680"
    PAD = 28  # margen interno de las tarjetas (en las capturas es ~28)

    ESTILO_ENTRY = dict(height=42, corner_radius=8, fg_color="#FFFFFF", border_color="#CBD5E1", text_color="#1E293B")

    def crear_select(padre, valores, comando=None):
        """Desplegable blanco con borde, parecido a un <select> de la referencia."""
        return ctk.CTkComboBox(padre, values=valores, state="readonly", height=42, corner_radius=8,
                               fg_color="#FFFFFF", border_color="#CBD5E1", button_color="#FFFFFF",
                               button_hover_color="#F1F5F9", text_color="#1E293B",
                               dropdown_fg_color="#FFFFFF", dropdown_text_color="#1E293B",
                               dropdown_hover_color="#F1F5F9", font=("Arial", 13), command=comando)

    def boton_fila(padre, texto, comando):
        """Botones 'Editar' / 'Eliminar' azules con borde claro, como en la referencia."""
        return ctk.CTkButton(padre, text=texto, width=62, height=30, corner_radius=8, font=("Arial", 11, "bold"),
                             fg_color="#FFFFFF", text_color=AZUL, border_width=1, border_color="#BFD6E8",
                             hover_color="#EAF3F9", command=comando)

    def plural_terapeutas(n):
        return f"{n} terapeuta" if n == 1 else f"{n} terapeutas"

    # ===================== TARJETA TERAPEUTAS (columna derecha) =====================
    tarjeta_terapeutas = ctk.CTkFrame(vista, fg_color="#FFFFFF", corner_radius=14, border_width=1, border_color="#E2E8F0")
    tarjeta_terapeutas.grid(row=1, column=1, sticky="nsew", padx=(10, 5), pady=(0, 18))
    tarjeta_terapeutas.grid_columnconfigure(0, weight=1)

    ctk.CTkLabel(tarjeta_terapeutas, text="Nuevo terapeuta", font=("Arial", 15, "bold"),
                 text_color="#1E293B").grid(row=0, column=0, sticky="w", padx=PAD, pady=(22, 0))
    ctk.CTkLabel(tarjeta_terapeutas, text="Amplía tu equipo de especialistas.", font=("Arial", 12),
                 text_color="#64748B").grid(row=1, column=0, sticky="w", padx=PAD, pady=(0, 14))

    ctk.CTkLabel(tarjeta_terapeutas, text="Nombre completo", font=("Arial", 12, "bold"),
                 text_color="#334155").grid(row=2, column=0, sticky="w", padx=PAD)
    entry_nombre_ter = ctk.CTkEntry(tarjeta_terapeutas, placeholder_text="Ej. Camila Rodríguez", **ESTILO_ENTRY)
    entry_nombre_ter.grid(row=3, column=0, sticky="ew", padx=PAD, pady=(4, 12))

    ctk.CTkLabel(tarjeta_terapeutas, text="Especialidad", font=("Arial", 12, "bold"),
                 text_color="#334155").grid(row=4, column=0, sticky="w", padx=PAD)
    TXT_SELECCIONA = "Selecciona una especialidad"
    menu_esp_ter = crear_select(tarjeta_terapeutas, [TXT_SELECCIONA] + lista_especialidades)
    menu_esp_ter.set(TXT_SELECCIONA)
    menu_esp_ter.grid(row=5, column=0, sticky="ew", padx=PAD, pady=(4, 14))

    def guardar_terapeuta():
        nombre = entry_nombre_ter.get().strip()
        especialidad = menu_esp_ter.get()

        if not nombre:
            messagebox.showwarning("Campos incompletos", "Escribe el nombre del terapeuta.")
            return
        if especialidad not in lista_especialidades:
            messagebox.showwarning("Sin especialidad", "Selecciona una especialidad para el terapeuta.")
            return

        idx = estado_edicion["terapeuta"]

        # Evita el mismo terapeuta en la misma especialidad (ignora el que se está editando)
        if any(i != idx and t["nombre"].lower() == nombre.lower() and t["especialidad"] == especialidad
               for i, t in enumerate(lista_terapeutas)):
            messagebox.showwarning("Terapeuta duplicado", f"{nombre} ya está registrado en {especialidad}.")
            return
       
        id_esp = obtener_id_especialidad(especialidad)

        if idx is not None:
            actualizar_terapeuta(nombre, id_esp, idx)
            estado_edicion["terapeuta"] = None
            btn_registrar_ter.configure(text="+  Registrar terapeuta")
        else:
            crear_terapeuta(nombre, id_esp)

        recargar_terapeutas()

        entry_nombre_ter.delete(0, "end")
        menu_esp_ter.set(TXT_SELECCIONA)
        renderizar_terapeutas()
        renderizar_especialidades()      # actualiza el "N terapeutas" del catálogo
        if al_actualizar_datos:
            al_actualizar_datos()

    btn_registrar_ter = ctk.CTkButton(tarjeta_terapeutas, text="+  Registrar terapeuta", height=44, corner_radius=8,
                                      font=("Arial", 13, "bold"), fg_color=AZUL, hover_color=AZUL_HOVER,
                                      command=guardar_terapeuta)
    btn_registrar_ter.grid(row=6, column=0, sticky="ew", padx=PAD, pady=(0, 20))

    ctk.CTkLabel(tarjeta_terapeutas, text="TERAPEUTAS REGISTRADOS", font=("Arial", 11, "bold"),
                 text_color="#64748B").grid(row=7, column=0, sticky="w", padx=PAD)
    ctk.CTkLabel(tarjeta_terapeutas, text="Filtrar por especialidad", font=("Arial", 12, "bold"),
                 text_color="#334155").grid(row=8, column=0, sticky="w", padx=PAD, pady=(6, 4))

    filtro_esp_ter = crear_select(tarjeta_terapeutas, ["Todas"] + lista_especialidades,
                                  comando=lambda _valor: renderizar_terapeutas())
    filtro_esp_ter.set("Todas")
    filtro_esp_ter.grid(row=9, column=0, sticky="ew", padx=PAD, pady=(0, 8))

    lista_visual_terapeutas = ctk.CTkFrame(tarjeta_terapeutas, fg_color="transparent")
    lista_visual_terapeutas.grid(row=10, column=0, sticky="ew", padx=PAD, pady=(0, 20))
    lista_visual_terapeutas.grid_columnconfigure(0, weight=1)

    def editar_terapeuta_ui(indice):
        ter = lista_terapeutas[indice]
        entry_nombre_ter.delete(0, "end")
        entry_nombre_ter.insert(0, ter["nombre"])
        menu_esp_ter.set(ter["especialidad"])
        estado_edicion["terapeuta"] = indice
        btn_registrar_ter.configure(text="Guardar cambios")

    def eliminar_terapeuta_ui(indice):
        ter = lista_terapeutas[indice]
        if messagebox.askyesno("Eliminar terapeuta", f"¿Seguro que deseas eliminar a {ter['nombre']}?"):
            eliminar_terapeuta(indice)
            recargar_terapeutas()
            estado_edicion["terapeuta"] = None                  # el índice pudo cambiar
            btn_registrar_ter.configure(text="+  Registrar terapeuta")
            renderizar_terapeutas()
            renderizar_especialidades()
            if al_actualizar_datos:
                al_actualizar_datos()

    def renderizar_terapeutas(*args):
        for w in lista_visual_terapeutas.winfo_children():
            w.destroy()

        filtro = filtro_esp_ter.get()
        filtrados = [(i, t) for i, t in enumerate(lista_terapeutas)
                     if filtro == "Todas" or t["especialidad"] == filtro]

        if not filtrados:
            ctk.CTkLabel(lista_visual_terapeutas, text="No hay terapeutas para mostrar.", font=("Arial", 12),
                         text_color="#64748B").pack(anchor="w", pady=8)
            return
        
        

        for idx_real, ter in filtrados[:4]:
            ctk.CTkFrame(lista_visual_terapeutas, height=1, fg_color="#E2E8F0").pack(fill="x")
            fila = ctk.CTkFrame(lista_visual_terapeutas, fg_color="transparent")
            fila.pack(fill="x", pady=6)
            fila.grid_columnconfigure(0, weight=1)

            info = ctk.CTkFrame(fila, fg_color="transparent")
            info.grid(row=0, column=0, sticky="w")
            ctk.CTkLabel(info, text=ter["nombre"], font=("Arial", 13, "bold"), text_color="#1E293B").pack(anchor="w")
            ctk.CTkLabel(info, text=ter["especialidad"], font=("Arial", 11), text_color="#64748B").pack(anchor="w")

            acciones = ctk.CTkFrame(fila, fg_color="transparent")
            acciones.grid(row=0, column=1, sticky="e")
            boton_fila(acciones, "Editar", lambda i=idx_real: editar_terapeuta_ui(i)).pack(side="left", padx=(0, 6))
            boton_fila(acciones, "Eliminar", lambda i=idx_real: eliminar_terapeuta_ui(i)).pack(side="left")
        
        if len(filtrados) > 3:
            texto_mas_filtrados = ctk.CTkLabel(lista_visual_terapeutas, text=f"+{len(filtrados)-4} usuarios", anchor="center")
            texto_mas_filtrados.pack()

    # ===================== TARJETA ESPECIALIDADES (ancho completo) =====================
    tarjeta_especialidades = ctk.CTkFrame(vista, fg_color="#FFFFFF", corner_radius=14, border_width=1, border_color="#E2E8F0")
    tarjeta_especialidades.grid(row=2, column=0, columnspan=2, sticky="ew", padx=5, pady=(0, 18))
    tarjeta_especialidades.grid_columnconfigure(0, weight=1)

    ctk.CTkLabel(tarjeta_especialidades, text="Especialidades", font=("Arial", 15, "bold"),
                 text_color="#1E293B").grid(row=0, column=0, sticky="w", padx=PAD, pady=(22, 0))
    ctk.CTkLabel(tarjeta_especialidades, text="Administra el catálogo de terapias.", font=("Arial", 12),
                 text_color="#64748B").grid(row=1, column=0, sticky="w", padx=PAD, pady=(0, 14))

    ctk.CTkLabel(tarjeta_especialidades, text="Nombre de especialidad", font=("Arial", 12, "bold"),
                 text_color="#334155").grid(row=2, column=0, sticky="w", padx=PAD)
    entry_nombre_esp = ctk.CTkEntry(tarjeta_especialidades, placeholder_text="Ej. Fisioterapia", **ESTILO_ENTRY)
    entry_nombre_esp.grid(row=3, column=0, sticky="ew", padx=PAD, pady=(4, 12))

    def guardar_especialidad():
        nombre = entry_nombre_esp.get().strip()
        if not nombre:
            messagebox.showwarning("Campo incompleto", "Escribe el nombre de la especialidad.")
            return

        idx = estado_edicion["especialidad"]
        if any(i != idx and e.lower() == nombre.lower() for i, e in enumerate(lista_especialidades)):
            messagebox.showwarning("Especialidad duplicada", f"'{nombre}' ya existe.")
            return

        if idx is not None:
            actualizar_especialidad(nombre, idx)
            estado_edicion["especialidad"] = None
            btn_registrar_esp.configure(text="Agregar especialidad")
        else:
            crear_especialidad(nombre)

        recargar_especialidades()
        recargar_terapeutas()      # los terapeutas muestran el nombre nuevo

        entry_nombre_esp.delete(0, "end")
        sincronizar_combos_especialidad()
        renderizar_especialidades()
        renderizar_terapeutas()
        if al_actualizar_datos:
            al_actualizar_datos()

    btn_registrar_esp = ctk.CTkButton(tarjeta_especialidades, text="Agregar especialidad", height=44, corner_radius=8, font=("Arial", 13, "bold"), fg_color=AZUL, hover_color=AZUL_HOVER,
    command=guardar_especialidad)
    btn_registrar_esp.grid(row=4, column=0, sticky="ew", padx=PAD, pady=(0, 20))

    ctk.CTkLabel(tarjeta_especialidades, text="CATÁLOGO DE ESPECIALIDADES", font=("Arial", 11, "bold"),
    text_color="#64748B").grid(row=5, column=0, sticky="w", padx=PAD, pady=(0, 6))

    lista_visual_especialidades = ctk.CTkFrame(tarjeta_especialidades, fg_color="transparent")
    lista_visual_especialidades.grid(row=6, column=0, sticky="ew", padx=PAD, pady=(0, 20))
    lista_visual_especialidades.grid_columnconfigure(0, weight=1)

    def editar_especialidad_ui(indice):
        entry_nombre_esp.delete(0, "end")
        entry_nombre_esp.insert(0, lista_especialidades[indice])
        estado_edicion["especialidad"] = indice
        btn_registrar_esp.configure(text="Guardar cambios")

    def eliminar_especialidad_ui(indice):
        nombre = lista_especialidades[indice]
        if any(t["especialidad"] == nombre for t in lista_terapeutas):
            messagebox.showwarning("Especialidad en uso", f"'{nombre}' tiene terapeutas asignados. Elimínalos o cámbialos primero.")
            return
        if messagebox.askyesno("Eliminar especialidad", f"¿Seguro que deseas eliminar '{nombre}'?"):
            eliminar_especialidad(indice)
            recargar_especialidades()
            estado_edicion["especialidad"] = None
            btn_registrar_esp.configure(text="Agregar especialidad")
            sincronizar_combos_especialidad()
            renderizar_especialidades()
            if al_actualizar_datos:
                al_actualizar_datos()

    def renderizar_especialidades():
        for w in lista_visual_especialidades.winfo_children():
            w.destroy()

        if not lista_especialidades:
            ctk.CTkLabel(lista_visual_especialidades, text="Aún no hay especialidades.", font=("Arial", 12),
            text_color="#64748B").pack(anchor="w", pady=8)
            return

        for i, nombre in enumerate(lista_especialidades):
            ctk.CTkFrame(lista_visual_especialidades, height=1, fg_color="#E2E8F0").pack(fill="x")
            fila = ctk.CTkFrame(lista_visual_especialidades, fg_color="transparent")
            fila.pack(fill="x", pady=8)
            fila.grid_columnconfigure(0, weight=1)

            cantidad = sum(1 for t in lista_terapeutas if t["especialidad"] == nombre)
            info = ctk.CTkFrame(fila, fg_color="transparent")
            info.grid(row=0, column=0, sticky="w")
            ctk.CTkLabel(info, text=nombre, font=("Arial", 13, "bold"), text_color="#1E293B").pack(anchor="w")
            ctk.CTkLabel(info, text=plural_terapeutas(cantidad), font=("Arial", 11), text_color="#64748B").pack(anchor="w")

            acciones = ctk.CTkFrame(fila, fg_color="transparent")
            acciones.grid(row=0, column=1, sticky="e")
            boton_fila(acciones, "Editar", lambda k=i: editar_especialidad_ui(k)).pack(side="left", padx=(0, 6))
            boton_fila(acciones, "Eliminar", lambda k=i: eliminar_especialidad_ui(k)).pack(side="left")

    # ===================== SINCRONIZACIÓN DE DESPLEGABLES =====================
    def sincronizar_combos_especialidad():
        """Recarga los dos desplegables de especialidad cuando cambia el catálogo."""
        menu_esp_ter.configure(values=[TXT_SELECCIONA] + lista_especialidades)
        if menu_esp_ter.get() not in lista_especialidades:
            menu_esp_ter.set(TXT_SELECCIONA)

        filtro_esp_ter.configure(values=["Todas"] + lista_especialidades)
        if filtro_esp_ter.get() not in lista_especialidades:
            filtro_esp_ter.set("Todas")
        renderizar_terapeutas()



    # [ESPACIO 5: CARGA INICIAL Y RETORNO DE LA VISTA]
    sincronizar_combos_especialidad()   # carga los desplegables y dibuja los terapeutas
    renderizar_pacientes()
    renderizar_especialidades()

    return vista