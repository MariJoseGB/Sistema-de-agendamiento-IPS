import customtkinter as ctk
from tkinter import messagebox
from tkcalendar import Calendar
from src.pacientes import leer_pacientes
from src.especialidades import leer_especialidades
from src.terapeutas import leer_terapeutas
from src.agenda import crear_citas, leer_citas

#TODO: donde luego importaremos pacientes.py, terapeutas.py y agenda.py.

def contruir_vista_agendar(contenedor_padre, al_ir_a_registros = None, al_guardar_cita = None): 
                
    def guardar_cita():
        nombreg = desplegable_paciente.get()
        
        for i in lista_pacientes:
            if i[0] == nombreg:
                eps = i[2]
        
        especialidadg = desplegable_especialidad.get()
        terapeutag = desplegable_terapeuta.get()
        fechag = campo_fecha.selection_get()
        horag = desplegable_hora.get()
        
        if nombreg == "Selecciona un paciente..." or horag == "Selecciona una hora" or especialidadg == "Selecciona una especialidad..." or terapeutag == "Selecciona un terapeuta":
            messagebox.showwarning("Error", "Llene todos los campos")
            return
        
        ids_citas = []
        
        for datos in lista_citas:
            if datos and datos[0].isdigit():
                ids_citas.append(int(datos[0]))

        siguiente_numero = max(ids_citas, default=0) + 1

        id_cita = f"{siguiente_numero:03d}"

        print(f"{id_cita}, {nombreg}, {eps}, {especialidadg}, {terapeutag}, {fechag}, {horag}")
        crear_citas(id_cita, nombreg, eps, especialidadg, terapeutag, fechag, horag)
        messagebox.showinfo("Cita creada", "La cita fue creada con exito")
        desplegable_paciente.set("Selecciona un paciente...")
        desplegable_especialidad.set("Selecciona una especialidad...")
        desplegable_terapeuta.set("Primero escoge una especialidad")
        desplegable_hora.set("Selecciona una hora")
        desplegable_terapeuta.configure(state="disabled")
        desplegable_hora.configure(state="disabled")
    
    lista_citas = leer_citas()
    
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

    lista_pacientes = leer_pacientes()
    opciones_pacientes = []

    for i in lista_pacientes:
        opciones_pacientes.append(i[0])

    #desplebale paciente
    desplegable_paciente = ctk.CTkOptionMenu(fila_paciente, values = opciones_pacientes, height = 40, corner_radius = 10,
    fg_color = "#F1F5F9", button_color = "#F1F5F9", button_hover_color = "#E2E8F0", text_color = "#0F172A", dropdown_fg_color = "#FFFFFF")
    # en values = ["selecciona un paciente"] cuando se conecten paciente.py y terapeutas.py, se remplaza por la lista cargada de .csv
    desplegable_paciente.grid(row = 0, column = 0, padx = (0,8), sticky = "ew")
    
    # Esto pone el texto inicial sin agregarlo como una opción seleccionable
    desplegable_paciente.set("Selecciona un paciente...")

    boton_nuevo_paciente = ctk.CTkButton(fila_paciente, text = "+ Nuevo", width = 80, height = 40, corner_radius = 10, fg_color = "#ECFDF5",
    hover_color = "#D1FAE5", border_width = 1, border_color = "#D1FAE5", text_color = "#0F766E", font = ("arial", 12, "bold"), command = al_ir_a_registros)
    boton_nuevo_paciente.grid(row = 0, column = 1 )

    #columna derecha (1) depegable de especialidades
    etiqueta_especialidad = ctk.CTkLabel(cuadricula_campos, text = "especialidad", font = ("arial", 12, "bold"), text_color = "#0F172A")
    etiqueta_especialidad.grid(row = 0, column = 1, padx = (10,0), pady = (0,5), sticky = "w" )

    lista_especialidades = leer_especialidades()
    opciones_especialidades = []
    
    for i in lista_especialidades:
        opciones_especialidades.append(i[1])
    
    # desplegable especialidad
    desplegable_especialidad = ctk.CTkOptionMenu(cuadricula_campos, values = opciones_especialidades, height = 40, corner_radius = 10,
    fg_color = "#F1F5F9", button_color = "#F1F5F9", button_hover_color = "#E2E8F0", text_color = "#0F172A", dropdown_fg_color = "#FFFFFF")
    #igualmete se conectara la base de datos 
    desplegable_especialidad.grid(row = 1, column = 1, padx = (10,0), pady = (0,15), sticky = "ew")
    desplegable_especialidad.set("Selecciona una especialidad...")

    #fila 2: terapeuta
    etiqueta_terapeuta = ctk.CTkLabel(cuadricula_campos, text = "Terapeuta", font = ("arial", 12, "bold"), text_color = "#0F172A")
    etiqueta_terapeuta.grid(row = 2, column = 0, padx = (0,10), pady = (0,5), sticky = "w")

# values: recibe una lista con las opciones que verá el usuario al abrir el menú
# state: controla si el menú se puede usar ("normal") o está bloqueado ("disabled")

    #desplegable terapeuta
    desplegable_terapeuta = ctk.CTkOptionMenu(cuadricula_campos, values=["Selecciona un terapeuta"],height = 40, corner_radius = 10, fg_color = "#F1F5F9",
    button_color = "#F1F5F9", button_hover_color = "#E2E8F0", text_color = "#0F172A", dropdown_fg_color = "#FFFFFF", state = "disabled") 
    desplegable_terapeuta.grid(row = 3, column = 0, padx = (0,10), pady = (0,15), sticky = "ew")
    desplegable_terapeuta.set("Primero escoge una especialidad")

    lista_terapeutas = leer_terapeutas()

    #funcion que se ejecuta cada que el usuario cambia de especialidad
    def al_cambiar_especialidad(esp_elegida):
    #TODO: Conectar con terapeutas.py para traer la lista real desde terapeutas.csv

        id_esp_elegida = None
        opciones_terapeutas = []
            
        for j in lista_especialidades:
            if j[1] == esp_elegida:
                id_esp_elegida = j[0]
                    
        for i in lista_terapeutas:
            if id_esp_elegida == i[2]:
                opciones_terapeutas.append(i[1])

        if opciones_terapeutas:
        # Si hay terapeutas, actualizamos las opciones (values) y activamos el menú (state="normal")
            desplegable_terapeuta.configure(values = opciones_terapeutas, state = "normal")
            desplegable_terapeuta.set("Selecciona un terapeuta")
        else:
        # Si no hay terapeutas, dejamos el aviso y bloqueamos el menú (state="disabled")
            desplegable_terapeuta.configure(values = ["No hay terapeutas disponibles"], state = "disabled")
            desplegable_terapeuta.set("No hay terapeutas disponible")
            
        actualizar_disponibilidad()
        desplegable_hora.configure(state="disabled")
        desplegable_hora.set("Selecciona una hora")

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
        "8:00 AM", "9:00 AM", "10:00 AM", "11:00 AM",
        "2:00 PM", "3:00 PM", "4:00 PM", "5:00 PM"
    ]

    desplegable_hora = ctk.CTkOptionMenu(cuadricula_campos, values = horas_disponibles, height = 40, corner_radius = 10, fg_color = "#F1F5F9", state="disabled",
    button_color = "#F1F5F9", button_hover_color = "#E2E8F0", text_color = "#0F172A", dropdown_fg_color = "#FFFFFF")
    desplegable_hora.grid(row=9, column=0, padx=(0, 10), pady=(0, 10), sticky="ew")
    desplegable_hora.set("Selecciona una hora")

    # BOTÓN GUARDAR CITA 
    btn_guardar_cita = ctk.CTkButton(tarjeta_formulario, text = "📅  Guardar cita", command=guardar_cita, width = 155, height = 42, corner_radius = 10, fg_color = "#2563EB",
    hover_color = "#1D4ED8", text_color = "#FFFFFF", font = ("arial", 13, "bold"))
    btn_guardar_cita.pack(anchor="e", padx=25, pady=(0, 22))

    # DISPONIBILIDAD DEL TERAPEUTA
    tarjeta_disponibilidad = ctk.CTkFrame(vista, fg_color="#FFFFFF", corner_radius=12, border_width=1, border_color="#E2E8F0")
    tarjeta_disponibilidad.pack(fill="x", pady=(0, 14))

    # Contenedor horizontal para título a la izquierda y pastilla a la derecha
    cabecera_disp = ctk.CTkFrame(tarjeta_disponibilidad, fg_color="transparent")
    cabecera_disp.pack(fill="x", padx=25, pady=(20, 18))

    # cabecera con titulo
    texto_disp = ctk.CTkFrame(cabecera_disp, fg_color="transparent")
    texto_disp.pack(side="left")

    titulo_disp = ctk.CTkLabel(texto_disp, text="Disponibilidad del terapeuta", font=("arial", 16, "bold"), text_color="#0F172A")
    titulo_disp.pack(anchor="w", pady=(0, 2))

    subtitulo_disp = ctk.CTkLabel(texto_disp, text = "Bloques para el terapeuta y la fecha seleccionados. Los horarios ocupados muestran el paciente asignado.", font = ("arial", 12), text_color = "#64748B")
    subtitulo_disp.pack(anchor="w")

    # recuadro lunes-viernes
    pastilla_disp = ctk.CTkFrame(cabecera_disp, fg_color = "#ECFDF5", corner_radius = 12)
    pastilla_disp.pack(side = "right", anchor = "n")

    lbl_pastilla_disp = ctk.CTkLabel(pastilla_disp, text = "Lunes a viernes", font = ("arial", 11, "bold"),text_color = "#0F766E")
    lbl_pastilla_disp.pack(padx=12, pady=4)

    # Contenedor donde irá el mensaje inicial 
    contenedor_bloques_disp = ctk.CTkFrame(tarjeta_disponibilidad, fg_color = "transparent")
    contenedor_bloques_disp.pack(fill = "x", padx = 25, pady = (6, 24))

    lbl_mensaje_disp = ctk.CTkLabel(contenedor_bloques_disp, text = "Selecciona un terapeuta y una fecha para ver sus horarios.", font = ("arial", 12), text_color = "#64748B")
    lbl_mensaje_disp.pack(anchor="w")

    BLOQUES_HORARIOS = ["8:00 AM", "9:00 AM", "10:00 AM", "11:00 AM", "2:00 PM", "3:00 PM", "4:00 PM"]
    DIAS_ES = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
    MESES_ES = ["", "enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]

    def actualizar_disponibilidad(select_terapeuta=None):
        
        desplegable_hora.configure(state="normal")
        
        if select_terapeuta is None:
            select_terapeuta = desplegable_terapeuta.get()
        
        select_fecha = campo_fecha.selection_get()
        
        horarios_ocupados = {}
        horarios_actualizados = []
        
        for i in horas_disponibles:
            horarios_actualizados.append(i)
        
        for datos in lista_citas:
            if datos[4] == select_terapeuta and datos[5] == str(select_fecha):
                horarios_ocupados[datos[6]] = datos[1]
                for i in horas_disponibles:
                    if i == datos[6]:
                        horarios_actualizados.remove(i)
        
        desplegable_hora.configure(values=horarios_actualizados)
        
        # Actualiza la etiqueta debajo del calendario con la fecha en texto largo
        fecha_obj = campo_fecha.selection_get()
        if fecha_obj:
            dia_semana = DIAS_ES[fecha_obj.weekday()]
            mes_nombre = MESES_ES[fecha_obj.month]
            lbl_ayuda_fecha.configure(text=f"Fecha seleccionada: {dia_semana}, {fecha_obj.day} de {mes_nombre} de {fecha_obj.year}")

        # Limpia el contenedor de disponibilidad antes de redibujar
        for widget in contenedor_bloques_disp.winfo_children():
            widget.destroy()

        terapeuta = desplegable_terapeuta.get()
        estados_vacios = ["Primero escoge una especialidad","Selecciona un terapeuta","No hay terapeutas disponible","No hay terapeutas disponibles" ]

        if terapeuta in estados_vacios:
            lbl_vacio = ctk.CTkLabel(contenedor_bloques_disp, text = "Selecciona un terapeuta y una fecha para ver sus horarios.", font = ("arial", 12), text_color = "#64748B")
            lbl_vacio.pack(anchor="w")

            return

        # Dibuja la cuadrícula de 4 columnas con los bloques horarios
        grid_bloques = ctk.CTkFrame(contenedor_bloques_disp, fg_color="transparent")
        grid_bloques.pack(fill="x")
        grid_bloques.grid_columnconfigure((0, 1, 2, 3), weight=1, uniform="bloques_hora")

        for idx, hora in enumerate(BLOQUES_HORARIOS):
            fila = idx // 4
            col = idx % 4
            paciente_asignado = horarios_ocupados.get(hora)

            if paciente_asignado:
                fondo, borde, color_estado = "#FEF2F2", "#FECACA", "#DC2626"
                texto_estado = f"• {paciente_asignado}"
            else:
                fondo, borde, color_estado = "#F0FDF4", "#DCFCE7", "#16A34A"
                texto_estado = "• Disponible"

            tarjeta_hora = ctk.CTkFrame(grid_bloques, fg_color = fondo, corner_radius = 10, border_width = 1, border_color = borde)
            tarjeta_hora.grid(
                row = fila, column = col, padx = (0 if col == 0 else 6, 0 if col == 3 else 6),pady=(0, 10),sticky = "ew")

            lbl_h = ctk.CTkLabel(tarjeta_hora, text=hora, font=("arial", 13, "bold"), text_color="#0F172A")
            lbl_h.pack(anchor="w", padx=14, pady=(12, 2))

            lbl_est = ctk.CTkLabel(tarjeta_hora, text=texto_estado, font=("arial", 11, "bold"), text_color=color_estado)
            lbl_est.pack(anchor="w", padx=14, pady=(0, 12))
        desplegable_hora.set("Selecciona una hora")

    # Conecta los cambios de terapeuta y fecha con la actualización visual
    desplegable_terapeuta.configure(command=actualizar_disponibilidad)
    campo_fecha.bind("<<CalendarSelected>>", lambda _: actualizar_disponibilidad())

    # NOTA AL PIE DE LA VISTA
    lbl_pie_agendar = ctk.CTkLabel(vista, text = "El sistema comprueba automáticamente los cruces del paciente y del terapeuta. Las citas antiguas sin fecha específica se consideran semanales.",
    font = ("arial", 11), text_color = "#64748B")
    lbl_pie_agendar.pack(anchor = "w", pady = (0, 10))

    return vista


