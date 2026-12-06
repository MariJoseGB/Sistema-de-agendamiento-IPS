import customtkinter as ctk
from tkcalendar import Calendar
from src.pacientes import leer_pacientes
from src.agenda import leer_citas

#TODO: donde luego importaremos pacientes.py, terapeutas.py y agenda.py.

def contruir_vista_cronograma(contenedor_padre, al_ir_a_registros = None): 
    
    lista_pacientes = leer_pacientes()
    lista_citas = leer_citas()
    
    #marco principal de la vista con barra de desplazamiento
    vista = ctk.CTkFrame(contenedor_padre, fg_color = "#F8FAFC")

    #TARJETA BLANCA PRINCIPAL PARA NUEVA CITA
    tarjeta_formulario = ctk.CTkFrame(vista, fg_color = "#FFFFFF", corner_radius = 12, border_width = 1, border_color = "#E2E8F0" )
    tarjeta_formulario.pack(fill = "x", pady = (0,24))
    
    #TITULO DENTRO DE LA TARJETA
    titulo_formulario = ctk.CTkLabel(tarjeta_formulario, text = "Cronograma por paciente", font = ("arial",16, "bold"), text_color = "#0F172A")
    titulo_formulario.pack(anchor = "w", padx = 25, pady = (20,2))
    
    #SUBTITULO DENTRO DE LA TARJETA
    subtitulo_formulario = ctk.CTkLabel(tarjeta_formulario, text = "Buscar por nombre o código interno para consultar sus terapias.", font = ("arial", 12 ), text_color = "#64748B")
    subtitulo_formulario.pack(anchor = "w", padx = 25, pady = (0,18))
    
    #CAMPOS DEL FORMULARIO
    cuadricula_campos = ctk.CTkFrame(tarjeta_formulario, fg_color = "transparent")
    cuadricula_campos.pack(fill = "x", padx = 25, pady = (0,18))
    cuadricula_campos.grid_columnconfigure((0), weight = 1, uniform = "grupo_de_campos")
    
    etiqueta_paciente = ctk.CTkLabel(cuadricula_campos, text = "Buscar paciente", font = ("arial", 12, "bold"), text_color = "#0F172A")
    etiqueta_paciente.grid(row = 0, column = 0, padx = (0,10), pady = (0,5), sticky = "w")
    
    # 1. Cambia CTkComboBox por CTkEntry para poder escribir y filtrar
    entrada_info = ctk.CTkEntry(
        cuadricula_campos,
        placeholder_text="Escribe un nombre o código interno",
        fg_color="transparent",
        height=40,
        corner_radius=10
    )
    entrada_info.grid(row=1, column=0, padx=0, pady=(0, 5), sticky="ew")

    # 2. Tu contenedor exactamente igual
    cuadricula_pacientes = ctk.CTkFrame(
        cuadricula_campos,
        fg_color="transparent",
        border_width=1,
        border_color="#E2E8F0",
        corner_radius=10
    )
    cuadricula_pacientes.grid(row=2, column=0, padx=0, pady=(5, 15), sticky="ew")
    cuadricula_pacientes.grid_columnconfigure(0, weight=1)

    # 3. Función que dibuja/filtra dentro de cuadricula_pacientes
    def actualizar_lista_pacientes(event=None):
        # Limpia lo que estaba dibujado antes
        for widget in cuadricula_pacientes.winfo_children():
            widget.destroy()

        texto_busqueda = entrada_info.get().strip().lower()

        # Si hay texto escrito, filtra por nombre o código; si está vacío, usa todos
        if texto_busqueda:
            filtrados = [
                p for p in lista_pacientes
                if texto_busqueda in p[0].lower() or texto_busqueda in p[1].lower()
            ]
        else:
            filtrados = lista_pacientes

        # Toma máximo 3 resultados (como ya lo tenías)
        mostrados = filtrados[:3]
        total_mostrados = len(mostrados)

        # Si no hay coincidencias, muestra un aviso limpio dentro del mismo cuadro
        if total_mostrados == 0:
            lbl_vacio = ctk.CTkLabel(
                cuadricula_pacientes,
                text="No se encontraron pacientes",
                font=("arial", 12),
                text_color="#64748B"
            )
            lbl_vacio.grid(row=0, column=0, padx=16, pady=14, sticky="w")
            return

        filas = 0
        for indice, fila in enumerate(mostrados):
            nombre = fila[0]
            codigo = fila[1]
            eps = fila[2]

            contenedor_paciente = ctk.CTkFrame(
                cuadricula_pacientes,
                fg_color="transparent",
                corner_radius=0,
                cursor="hand2"
            )
            # Corregido: usa total_mostrados para que el padding inferior aplique al último visible
            pad_arriba = 6 if indice == 0 else 0
            pad_abajo = 6 if indice == total_mostrados - 1 else 0
            contenedor_paciente.grid(row=filas, column=0, padx=2, pady=(pad_arriba, pad_abajo), sticky="ew")
            contenedor_paciente.grid_columnconfigure(0, weight=1)

            lbl_nombre = ctk.CTkLabel(
                contenedor_paciente,
                text=nombre,
                font=("arial", 14, "bold"),
                height=18,
                text_color="#0F172A",
                anchor="w"
            )
            lbl_nombre.grid(row=0, column=0, padx=16, pady=(10, 0), sticky="ew")

            lbl_eps = ctk.CTkLabel(
                contenedor_paciente,
                text=f"{codigo} ° {eps}",
                font=("arial", 10),
                height=18,
                text_color="#6B7180",
                anchor="w"
            )
            lbl_eps.grid(row=1, column=0, padx=16, pady=(2, 10), sticky="ew")

            filas += 1

            # Línea divisora (solo entre elementos, no después del último)
            if indice < total_mostrados - 1:
                separador = ctk.CTkFrame(cuadricula_pacientes, height=1, fg_color="#E2E8F0", corner_radius=0)
                separador.grid(row=filas, column=0, padx=1, sticky="ew")
                filas += 1

            # Importante: pasar c=fila (el paciente filtrado actual) y no lista_pacientes[indice]
            for widget in (contenedor_paciente, lbl_nombre, lbl_eps):
                widget.bind("<Button-1>", lambda event, c=fila: al_seleccionar_paciente(c))
                widget.bind("<Enter>", lambda e, f=contenedor_paciente: f.configure(fg_color="#E2E8F0"))
                widget.bind("<Leave>", lambda e, f=contenedor_paciente: f.configure(fg_color="transparent"))

        maximo = len(filtrados)
        
        if maximo > 3:
            existen_mas = ctk.CTkLabel(cuadricula_pacientes, text=f"+{maximo-3} usuarios", anchor="center", fg_color="transparent")
            existen_mas.grid(pady=(5,10))

    # 4. Conecta el buscador al teclado y carga los primeros 3 al iniciar
    entrada_info.bind("<KeyRelease>", actualizar_lista_pacientes)
    actualizar_lista_pacientes()

    tarjeta_muestra = None #creado para crear y eliminar la tarjeta que muestra las citas
    
    def funcion_borrar():
        nonlocal tarjeta_muestra
        # Si ya existe una tarjeta dibujada en pantalla, la elimina por completo
        if tarjeta_muestra is not None:
            tarjeta_muestra.destroy()
            tarjeta_muestra = None
    
    def al_seleccionar_paciente(codigo):
        nonlocal tarjeta_muestra
        funcion_borrar()
        
        print(f"Paciente seleccionado: {codigo}")
        
        nombre_select = codigo[0]
        codigo_select = codigo[1]
        eps_select = codigo[2]
        
        citas_totales = []
        
        for lista in lista_citas:
            if lista[1] == codigo[0]:
                citas_totales.append(lista)
        
        tarjeta_muestra = ctk.CTkFrame(
            vista,
            fg_color="#FFFFFF",
            corner_radius=12,
            border_width=1,
            border_color="#E2E8F0"
        )
        tarjeta_muestra.pack(fill="x", pady=(0, 24))

        contenido_muestra = ctk.CTkFrame(
            tarjeta_muestra,
            fg_color="#FFFFFF",
            corner_radius=12,
            border_width=1,
            border_color="#E2E8F0"
        )
        contenido_muestra.pack(fill="x", padx = 25, pady=(50, 24))

        encabezado = ctk.CTkFrame(
            contenido_muestra,
            fg_color="#F1F5F9",
            corner_radius=11
        )
        encabezado.pack(fill="x", padx=1, pady=(1, 0))

        parche_recto = ctk.CTkFrame(encabezado, fg_color="#F1F5F9", corner_radius=0, height=11)
        parche_recto.place(relx=0, rely=1.0, relwidth=1.0, anchor="sw")

        titulo_formulario = ctk.CTkLabel(
            encabezado,
            text="IPS de Rehabilitacion",
            font=("arial", 16, "bold"),
            text_color="#0F172A"
        )
        titulo_formulario.pack(anchor="w", padx=25, pady=(20, 2))

        subtitulo_formulario = ctk.CTkLabel(
            encabezado,
            text="Cronograma de terapias programadas",
            font=("arial", 12),
            text_color="#64748B"
        )
        subtitulo_formulario.pack(anchor="w", padx=25, pady=(0, 18))

        separador = ctk.CTkFrame(contenido_muestra, fg_color="#E2E8F0", height=1, corner_radius=0)
        separador.pack(fill="x", padx=1)

        cuerpo_inferior = ctk.CTkFrame(contenido_muestra, fg_color="transparent", corner_radius=11, border_color="#14EA78")
        cuerpo_inferior.pack(fill="both", expand=True, padx=2, pady=(0, 2))

        cuadricula_campos = ctk.CTkFrame(cuerpo_inferior, fg_color = "transparent")
        cuadricula_campos.pack(fill = "x", padx = 25, pady = (0,18))
        cuadricula_campos.grid_columnconfigure((0, 1, 2, 3, 4), weight = 1, uniform = "grupo_de_datos")
        
        texto_nombre = ctk.CTkLabel(cuadricula_campos, text="Paciente", font=("Arial", 13), fg_color="transparent", text_color="gray")
        texto_nombre.grid(row=0, column=0, sticky="w", padx=(0, 40), pady=(10, 0))

        texto_codigo = ctk.CTkLabel(cuadricula_campos, text="Código interno", font=("Arial", 13), fg_color="transparent", text_color="gray")
        texto_codigo.grid(row=0, column=1, sticky="w", padx=(0, 20), pady=(10, 0))
        
        texto_eps = ctk.CTkLabel(cuadricula_campos, text="EPS", font=("Arial", 13), fg_color="transparent", text_color="gray")
        texto_eps.grid(row=0, column=2, sticky="w", padx=(0, 20), pady=(10, 0))
        
        dato_nombre = ctk.CTkLabel(cuadricula_campos, text=nombre_select, font=("Arial", 13, "bold"), fg_color="transparent")
        dato_nombre.grid(row=1, column=0, sticky="w", padx=(0, 40), pady=(0, 5))

        dato_codigo = ctk.CTkLabel(cuadricula_campos, text=codigo_select, font=("Arial", 13, "bold"), fg_color="transparent")
        dato_codigo.grid(row=1, column=1, sticky="w", padx=(0, 20), pady=(0, 5))
        
        dato_eps = ctk.CTkLabel(cuadricula_campos, text=eps_select, font=("Arial", 13, "bold"), fg_color="transparent")
        dato_eps.grid(row=1, column=2, sticky="w", padx=(0, 20), pady=(0, 5))
        
        cuadricula_campos_mini = ctk.CTkFrame(cuadricula_campos)
        cuadricula_campos_mini.grid(row=2, column=0, columnspan=5, sticky="ew", pady=(10, 0))
        cuadricula_campos_mini.grid_columnconfigure((0), weight=1)
        
        cuadricula_campos_mini_title = ctk.CTkFrame(cuadricula_campos_mini, fg_color="#F1F5F9")
        cuadricula_campos_mini_title.grid(row=2, column=0, columnspan=5, sticky="ew", pady=(0, 0))
        cuadricula_campos_mini_title.grid_columnconfigure((0, 1, 2, 3, 4), weight=1, uniform="cols_tabla")
        
        texto_especialidad = ctk.CTkLabel(cuadricula_campos_mini_title, text="ESPECIALIDAD", font=("Arial", 13, "bold"), fg_color="transparent", text_color="blue")
        texto_especialidad.grid(row=2, column=0, sticky="w", padx=20, pady=(8, 8))

        texto_terapeuta = ctk.CTkLabel(cuadricula_campos_mini_title, text="TERAPEUTA", font=("Arial", 13, "bold"), fg_color="transparent", text_color="blue")
        texto_terapeuta.grid(row=2, column=1, sticky="w", padx=20, pady=(8, 8))
        
        texto_dia = ctk.CTkLabel(cuadricula_campos_mini_title, text="DIA", font=("Arial", 13, "bold"), fg_color="transparent", text_color="blue")
        texto_dia.grid(row=2, column=2, columnspan=2, sticky="w", padx=20, pady=(8, 8))
        
        texto_hora = ctk.CTkLabel(cuadricula_campos_mini_title, text="HORA", font=("Arial", 13, "bold"), fg_color="transparent", text_color="blue")
        texto_hora.grid(row=2, column=4, sticky="w", padx=20, pady=(8, 8))
        
        cuadricula_campos_mini_text = ctk.CTkFrame(cuadricula_campos_mini)
        
        if not citas_totales:
            cuadricula_campos_mini_text.grid(row=3, column=0, columnspan=5, sticky="ew", pady=(0, 0))
            cuadricula_campos_mini_text.grid_columnconfigure((0), weight=1, uniform="cols_tabla")
            texto_no_citas = ctk.CTkLabel(cuadricula_campos_mini_text, text="No hay citas programadas para este paciente")
            texto_no_citas.grid(row=3, column=0, sticky="w", padx=10, pady=5)
        else:
            for indice, cita in enumerate(citas_totales):
                cuadricula_campos_mini_text.grid(row=3, column=0, columnspan=5, sticky="ew", pady=(0, 0))
                cuadricula_campos_mini_text.grid_columnconfigure((0, 1, 2, 3, 4), weight=1, uniform="cols_tabla")
                
                dato_especialidad = ctk.CTkLabel(cuadricula_campos_mini_text, text=cita[2], font=("Arial", 13, "bold"), fg_color="transparent")
                dato_especialidad.grid(row=indice+3, column=0, sticky="w", padx=20, pady=(8, 8))

                dato_terapeuta = ctk.CTkLabel(cuadricula_campos_mini_text, text=cita[3], font=("Arial", 13, "bold"), fg_color="transparent")
                dato_terapeuta.grid(row=indice+3, column=1, sticky="w", padx=20, pady=(8, 8))
                
                dato_dia = ctk.CTkLabel(cuadricula_campos_mini_text, text=cita[4], font=("Arial", 13, "bold"), fg_color="transparent")
                dato_dia.grid(row=indice+3, column=2, columnspan=2, sticky="w", padx=20, pady=(8, 8))
                
                dato_hora = ctk.CTkLabel(cuadricula_campos_mini_text, text=cita[5], font=("Arial", 13, "bold"), fg_color="transparent")
                dato_hora.grid(row=indice+3, column=4, sticky="w", padx=20, pady=(8, 8))
            
    
    return vista