import customtkinter as ctk
from tkcalendar import Calendar

#TODO: donde luego importaremos pacientes.py, terapeutas.py y agenda.py.

def contruir_vista_agendar(contenedor_padre, al_ir_a_registros = None, al_guardar_cita = None): 
    #marco principal de la vista con barra de desplazamiento
    vista = ctk.CTkFrame(contenedor_padre, fg_color = "#F8FAFC")

    #TARJETA BLANCA PRINCIPAL PARA NUEVA CITA
    tarjeta_formulario = ctk.CTkFrame(vista, fg_color = "#FFFFFF", corner_radius = 12, border_width = 1, border_color = "#E2E8F0" )
    tarjeta_formulario.pack(fill = "x" , pady = (0,24))
    
    #TITULO DENTRO DE LA TARJETA
    titulo_formulario = ctk.CTkLabel(tarjeta_formulario, text = "Nueva cita terapeutica", font = ("arial",16, "bold"), text_color = "#0F172A")
    titulo_formulario.pack(anchor = "w", padx = 25, pady = (20,2))
    
    #SUBTITULO DENTRO DE LA TARJETA
    subtitulo_formulario = ctk.CTkLabel(tarjeta_formulario, text = "Completa los datos para reservar un bloque de atención.", font = ("arial", 12 ), text_color = "#64748B")
    subtitulo_formulario.pack(anchor = "w", padx = 25, pady = (0,18))
    
    #CAMPOS DEL FORMULARIO
    cuadricula_campos = ctk.CTkFrame(tarjeta_formulario, fg_color = "transparent")
    cuadricula_campos.pack(fill = "x", padx = 25, pady = (0,18))
    cuadricula_campos.grid_columnconfigure((0,1), weight = 1, uniform = "grupo_de_campos")
    
    #FILA PACIENTE REGISTRADO Y ESPECIALIDAD
    # Columna izquierda (0): Etiqueta, desplegable de Paciente y botón "+ Nuevo"
    etiqueta_paciente = ctk.CTkLabel(cuadricula_campos, text = "Paciente registrado", font = ("arial", 12, "bold"), text_color = "#0F172A")
    etiqueta_paciente.grid(row = 0, column = 0, padx = (0,10), pady = (0,5), sticky = "w")

    fila_paciente = ctk.CTkFrame(cuadricula_campos, fg_color = "transparent")
    fila_paciente.grid(row = 1, column = 0, padx = (0,10), pady = (0,15), sticky = "ew")
    fila_paciente.grid_columnconfigure(0, weight = 1)

    #desplebale paciente
    desplegable_paciente = ctk.CTkOptionMenu(fila_paciente, values = ["selecciona un paciente..."], height = 40, corner_radius = 10,
    fg_color = "#F1F5F9", button_color = "#F1F5F9", button_hover_color = "#E2E8F0", text_color = "#0F172A", dropdown_fg_color = "#FFFFFF")
    # en values = ["selecciona un paciente"] cuando se conecten paciente.py y terapeutas.py, se remplaza por la lista cargada de .csv
    desplegable_paciente.grid(row = 0, column = 0, padx = (0,8), sticky = "ew")

    boton_nuevo_paciente = ctk.CTkButton(fila_paciente, text = "+ Nuevo", width = 80, height = 40, corner_radius = 10, fg_color = "#ECFDF5",
    hover_color = "#D1FAE5", border_width = 1, border_color = "#D1FAE5", text_color = "#0F766E", font = ("arial", 12, "bold"), command = al_ir_a_registros)
    boton_nuevo_paciente.grid(row = 0, column = 1 )

    #columna derecha (1) depegable de especialidades
    etiqueta_especialidad = ctk.CTkLabel(cuadricula_campos, text = "especialidad", font = ("arial", 12, "bold"), text_color = "#0F172A")
    etiqueta_especialidad.grid(row = 0, column = 1, padx = (10,0), pady = (0,5), sticky = "w" )

    # desplegable especialidad
    desplegable_especialidad = ctk.CTkOptionMenu(cuadricula_campos, values = ["selecciona una especialidad..."], height = 40, corner_radius = 10,
    fg_color = "#F1F5F9", button_color = "#F1F5F9", button_hover_color = "#E2E8F0", text_color = "#0F172A", dropdown_fg_color = "#FFFFFF")
    #igualmete se conectara la base de datos 
    desplegable_especialidad.grid(row = 1, column = 1, padx = (10,0), pady = (0,15), sticky = "ew")

    #fila 2: terapeuta
    etiqueta_terapeuta = ctk.CTkLabel(cuadricula_campos, text = "Terapeuta", font = ("arial", 12, "bold"), text_color = "#0F172A")
    etiqueta_terapeuta.grid(row = 2, column = 0, padx = (0,10), pady = (0,5), sticky = "w")

# values: recibe una lista con las opciones que verá el usuario al abrir el menú
# state: controla si el menú se puede usar ("normal") o está bloqueado ("disabled")

    #desplegable terapeuta
    desplegable_terapeuta = ctk.CTkOptionMenu(cuadricula_campos, values = ["Primero escoge una especialidad"], height = 40, corner_radius = 10, fg_color = "#F1F5F9",
    button_color = "#F1F5F9", button_hover_color = "#E2E8F0", text_color = "#0F172A", dropdown_fg_color = "#FFFFFF", state = "disabled") 
    desplegable_terapeuta.grid(row = 3, column = 0, padx = (0,10), pady = (0,15), sticky = "ew")

    #funcion que se ejecuta cada que el usuario cambia de especialidad
    def al_cambiar_especialidad(especialidad_elegida):
    #TODO: Conectar con terapeutas.py para traer la lista real desde terapeutas.csv
        lista_terapeutas = []

        if lista_terapeutas:
        # Si hay terapeutas, actualizamos las opciones (values) y activamos el menú (state="normal")
            desplegable_terapeuta.configure(values = lista_terapeutas, state = "normal")
            desplegable_terapeuta.set("Selecciona un terapeuta")
        else:
        # Si no hay terapeutas, dejamos el aviso y bloqueamos el menú (state="disabled")
            desplegable_terapeuta.configure(values = ["No hay terapeutas disponibles"], state = "disabled")
            desplegable_terapeuta.set("No hay terapeutas disponible")

    # Conectamos el desplegable de especialidad para que llame a la función al elegir una opción
    desplegable_especialidad.configure(command = al_cambiar_especialidad)

    #fila 3: fecha de la cita
    etiqueta_cita = ctk.CTkLabel(cuadricula_campos, text = "Fecha de la cita", font = ("arial", 12, "bold"), text_color = "#0F172A")
    etiqueta_cita.grid(row = 5, column = 0, padx = (0,10), pady = (0,6), sticky = "w")

    #calendario:
    campo_fecha = Calendar(
        cuadricula_campos,
        selectmode="day",
        date_pattern="yyyy-mm-dd",
        locale="es_ES",                  # Pone los meses y días en español
        showweeknumbers=False,           # Quita la columna gris oscura de los números de semana (40, 41, 42...)
        background="#FFFFFF",            # Cabecera blanca 
        foreground="#0F172A",            # Texto del mes en azul muy oscuro
        headersbackground="#F8FAFC",     # Fila de días (Lun, Mar...) en gris muy clarito
        headersforeground="#64748B",     # Letras de días en gris medio
        selectbackground="#10B981",      # Día seleccionado en verde esmeralda
        selectforeground="#FFFFFF",      # Número del día seleccionado en blanco
        normalbackground="#FFFFFF",      # Días entre semana en blanco puro
        normalforeground="#0F172A",      # Números en oscuro
        weekendbackground="#F8FAFC",     # Sábados y domingos en gris muy suave
        weekendforeground="#94A3B8",     # Números de fin de semana apagados
        othermonthbackground="#FFFFFF",  # Días de otros meses en blanco
        othermonthforeground="#CBD5E1",  # Números de otros meses muy claritos
        bordercolor="#E2E8F0",           # Borde exterior gris claro 
        borderwidth=1,
        font=("arial", 14)
    )

    campo_fecha.grid(row = 6, column = 0, padx = (0, 10), pady = (0, 16), sticky = "w")
    fecha_seleccionada = campo_fecha.get_date()  # Devuelve por ejemplo: "2026-11-28"

    # Texto de ayuda debajo del calendario
    lbl_ayuda_fecha = ctk.CTkLabel(cuadricula_campos, text = "Selecciona una fecha de lunes a viernes.", font = ("arial", 11),
    text_color="#64748B")
    lbl_ayuda_fecha.grid(row = 7, column = 0, padx = (0, 10), pady = (0, 16), sticky = "w")

    # fila 4: seleccionar hora
    etiqueta_hora = ctk.CTkLabel(cuadricula_campos, text = "Hora de la cita", font = ("arial", 12, "bold"), text_color = "#0F172A")
    etiqueta_hora.grid(row = 8, column = 0, padx = (0,10), pady = (0,5), sticky = "w")
    
    # desplegable seleccionar hora
# Desplegable seleccionar hora (justo debajo de etiqueta_hora)
    horas_disponibles = [
        "Selecciona una hora",
        "08:00 AM", "09:00 AM", "10:00 AM", "11:00 AM",
        "02:00 PM", "03:00 PM", "04:00 PM", "05:00 PM"
    ]

    desplegable_hora = ctk.CTkOptionMenu(cuadricula_campos, values = horas_disponibles, height = 40, corner_radius = 10, fg_color = "#F1F5F9",
    button_color = "#F1F5F9", button_hover_color = "#E2E8F0", text_color = "#0F172A", dropdown_fg_color = "#FFFFFF")
    desplegable_hora.grid(row=9, column=0, padx=(0, 10), pady=(0, 10), sticky="ew")

    # BOTÓN GUARDAR CITA 
    btn_guardar_cita = ctk.CTkButton(tarjeta_formulario, text = "📅  Guardar cita", width = 155, height = 42, corner_radius = 10, fg_color = "#2563EB",
    hover_color = "#1D4ED8", text_color = "#FFFFFF", font = ("arial", 13, "bold"))
    btn_guardar_cita.pack(anchor="e", padx=25, pady=(0, 22))



    return vista


