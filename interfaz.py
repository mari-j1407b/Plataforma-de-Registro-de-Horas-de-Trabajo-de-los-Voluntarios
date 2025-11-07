import tkinter as tk
from tkinter import messagebox, ttk
from main import iniciar_sesión, crear_usuario, guardar_usuario, Miembro, cargar_usuarios, cargar_horas, guardar_horas

# VENTANA PRINCIPAL (login)
ventana = tk.Tk()
ventana.title("Registro de Horas - ☆*.Guatemalans Can Lead･ﾟ✧")
ventana.geometry("800x500")
ventana.config(bg="#d6eaf8")
ventana.iconbitmap("Proyecto Registro de horas.ico")

# Variables globales
usuario_actual = None
rol_actual = None

# Cerrar el programa:
def salir():
    confirmar = messagebox.askyesno("Salir", "¿Salir del Registro de Horas?")
    if confirmar:
        ventana.destroy()

# Clase para botones redondeados
class RoundedButton(tk.Canvas):
    def __init__(self, parent, text, command, width=200, height=50, corner_radius=25, bg_color="#4fc3f7", hover_color="#29b6f6", text_color="#1a237e"):
        super().__init__(parent, width=width, height=height, highlightthickness=0, bg=parent.cget("bg"))
        self.command = command
        self.bg_color = bg_color
        self.hover_color = hover_color
        self.text_color = text_color
        self.corner_radius = corner_radius
        self.width = width
        self.height = height
        self.text = text
        
        self.draw_button(bg_color)
        
        # Eventos
        self.bind("<Button-1>", self.on_click)
        self.bind("<Enter>", self.on_enter)
        self.bind("<Leave>", self.on_leave)
    
    def draw_button(self, color):
        self.delete("all")
        # Dibujar rectángulo con bordes redondeados
        self.create_oval(0, 0, self.corner_radius*2, self.height, fill=color, outline=color)
        self.create_oval(self.width-self.corner_radius*2, 0, self.width, self.height, fill=color, outline=color)
        self.create_rectangle(self.corner_radius, 0, self.width-self.corner_radius, self.height, fill=color, outline=color)
        self.create_rectangle(0, self.corner_radius, self.width, self.height-self.corner_radius, fill=color, outline=color)
        
        # Dibujar el texto 
        self.create_text(self.width//2, self.height//2, text=self.text, font=("Arial", 14, "bold"), fill=self.text_color)
    
    def on_click(self, event):
        self.command()
    
    def on_enter(self, event):
        self.draw_button(self.hover_color)
        self.config(cursor="hand2")
    
    def on_leave(self, event):
        self.draw_button(self.bg_color)
        self.config(cursor="")

# Función para mostrar ventana de login
def mostrar_login():
    limpiar_ventana()
    
    frame_principal = tk.Frame(ventana, bg="#d6eaf8")
    frame_principal.place(relx=0.5, rely=0.5, anchor="center")

    # título
    titulo = tk.Label(
        frame_principal,
        text="REGISTRO DE HORAS",
        font=("Segoe UI", 35, "bold"),
        bg="#d6eaf8",
        fg="#1a237e"
    )
    titulo.pack(pady=40)

    # Frame para los botones
    frame_botones = tk.Frame(frame_principal, bg="#d6eaf8")
    frame_botones.pack(pady=20)

    # Botón Iniciar Sesión
    boton_iniciar = RoundedButton(
        frame_botones, 
        "Iniciar Sesión", 
        mostrar_inicio_sesion,
        width=220,
        height=55,
        corner_radius=27,
        bg_color="#0d1dd4",
        hover_color="#111eb2",
        text_color="#d6eaf8"
    )
    boton_iniciar.pack(pady=15)

    # Botón Salir
    boton_salir = RoundedButton(
        frame_botones, 
        "Salir", 
        salir,
        width=220,
        height=55,
        corner_radius=27,
        bg_color="#4fc3f7",
        hover_color="#29b6f6",
        text_color="#1a237e"
    )
    boton_salir.pack(pady=15)

# Función para mostrar ventana de inicio de sesión
def mostrar_inicio_sesion():
    limpiar_ventana()
    
    frame_principal = tk.Frame(ventana, bg="#d6eaf8")
    frame_principal.place(relx=0.5, rely=0.5, anchor="center")

    # título
    titulo = tk.Label(
        frame_principal,
        text="INICIAR SESIÓN",
        font=("Segoe UI", 30, "bold"),
        bg="#d6eaf8",
        fg="#1a237e"
    )
    titulo.pack(pady=30)

    # Frame para formulario
    frame_formulario = tk.Frame(frame_principal, bg="#d6eaf8")
    frame_formulario.pack(pady=20)

    # Usuario
    lbl_usuario = tk.Label(
        frame_formulario,
        text="Usuario:",
        font=("Arial", 12, "bold"),
        bg="#d6eaf8",
        fg="#1a237e"
    )
    lbl_usuario.grid(row=0, column=0, padx=10, pady=10, sticky="w")
    
    entry_usuario = tk.Entry(
        frame_formulario,
        font=("Arial", 12),
        width=25
    )
    entry_usuario.grid(row=0, column=1, padx=10, pady=10)

    # Contraseña
    lbl_password = tk.Label(
        frame_formulario,
        text="Contraseña:",
        font=("Arial", 12, "bold"),
        bg="#d6eaf8",
        fg="#1a237e"
    )
    lbl_password.grid(row=1, column=0, padx=10, pady=10, sticky="w")
    
    entry_password = tk.Entry(
        frame_formulario,
        font=("Arial", 12),
        width=25,
        show="*"
    )
    entry_password.grid(row=1, column=1, padx=10, pady=10)

    # Checkbox para mostrar contraseña
    mostrar_pass_var = tk.BooleanVar()
    checkbox_mostrar = tk.Checkbutton(
        frame_formulario,
        text="Mostrar contraseña",
        variable=mostrar_pass_var,
        command=lambda: toggle_password_visibility(entry_password, mostrar_pass_var),
        font=("Arial", 10),
        bg="#d6eaf8",
        fg="#1a237e",
        activebackground="#d6eaf8",
        activeforeground="#1a237e"
    )
    checkbox_mostrar.grid(row=2, column=1, padx=10, pady=5, sticky="w")

    def toggle_password_visibility(entry, var):
        if var.get():
            entry.config(show="")
        else:
            entry.config(show="*")

    def login():
        global usuario_actual, rol_actual
        usuario = entry_usuario.get().upper()
        password = entry_password.get()
        
        if not usuario or not password:
            messagebox.showerror("Error", "Por favor complete todos los campos")
            return
        
        # Simular login (debes integrar con tu función real)
        datos = cargar_usuarios()
        usuario_encontrado = None
        rol = None
        
        for coord in datos["Coordinadores"]:
            if coord["usuario"] == usuario and coord["contraseña"] == password:
                usuario_encontrado = coord
                rol = "coordinador"
                break
        
        if not usuario_encontrado:
            for vol in datos["Voluntarios"]:
                if vol["usuario"] == usuario and vol["contraseña"] == password:
                    usuario_encontrado = vol
                    rol = "voluntario"
                    break
        
        if usuario_encontrado:
            usuario_actual = usuario
            rol_actual = rol
            if rol == "coordinador":
                mostrar_menu_coordinador()
            else:
                mostrar_menu_voluntario()
        else:
            messagebox.showerror("Error", "Usuario o contraseña incorrectos")

    # Frame para botones
    frame_botones = tk.Frame(frame_principal, bg="#d6eaf8")
    frame_botones.pack(pady=20)

    # Botón Iniciar Sesión
    boton_login = RoundedButton(
        frame_botones, 
        "Iniciar Sesión", 
        login,
        width=200,
        height=50,
        corner_radius=25,
        bg_color="#0d1dd4",
        hover_color="#111eb2",
        text_color="#d6eaf8"
    )
    boton_login.pack(pady=10)

    # Botón Volver
    boton_volver = RoundedButton(
        frame_botones, 
        "Volver", 
        mostrar_login,
        width=200,
        height=50,
        corner_radius=25,
        bg_color="#4fc3f7",
        hover_color="#29b6f6",
        text_color="#1a237e"
    )
    boton_volver.pack(pady=10)

# Función para mostrar menú de coordinador
def mostrar_menu_coordinador():
    limpiar_ventana()
    
    frame_principal = tk.Frame(ventana, bg="#d6eaf8")
    frame_principal.place(relx=0.5, rely=0.5, anchor="center")

    # título
    titulo = tk.Label(
        frame_principal,
        text=f"COORDINADOR - {usuario_actual}",
        font=("Segoe UI", 25, "bold"),
        bg="#d6eaf8",
        fg="#1a237e"
    )
    titulo.pack(pady=30)

    # Frame para botones
    frame_botones = tk.Frame(frame_principal, bg="#d6eaf8")
    frame_botones.pack(pady=20)

    # Botones del menú coordinador
    botones_coordinador = [
        ("Gestionar Horas", mostrar_gestion_horas),
        ("Gestionar Usuarios", mostrar_gestion_usuarios),
        ("Cerrar Sesión", cerrar_sesion)
    ]

    for texto, comando in botones_coordinador:
        boton = RoundedButton(
            frame_botones, 
            texto, 
            comando,
            width=250,
            height=50,
            corner_radius=25,
            bg_color="#0d1dd4",
            hover_color="#111eb2",
            text_color="#d6eaf8"
        )
        boton.pack(pady=10)

# Función para mostrar menú de voluntario
def mostrar_menu_voluntario():
    limpiar_ventana()
    
    frame_principal = tk.Frame(ventana, bg="#d6eaf8")
    frame_principal.place(relx=0.5, rely=0.5, anchor="center")

    # título
    titulo = tk.Label(
        frame_principal,
        text=f"VOLUNTARIO - {usuario_actual}",
        font=("Segoe UI", 25, "bold"),
        bg="#d6eaf8",
        fg="#1a237e"
    )
    titulo.pack(pady=30)

    # Frame para botones
    frame_botones = tk.Frame(frame_principal, bg="#d6eaf8")
    frame_botones.pack(pady=20)

    # Botones del menú voluntario
    botones_voluntario = [
        ("Ingresar Horas", mostrar_ingresar_horas),
        ("Ver Mis Horas Aprobadas", mostrar_mis_horas_aprobadas),
        ("Cerrar Sesión", cerrar_sesion)
    ]

    for texto, comando in botones_voluntario:
        boton = RoundedButton(
            frame_botones, 
            texto, 
            comando,
            width=250,
            height=50,
            corner_radius=25,
            bg_color="#0d1dd4",
            hover_color="#111eb2",
            text_color="#d6eaf8"
        )
        boton.pack(pady=10)

# Función para mostrar gestión de horas (coordinador)
def mostrar_gestion_horas():
    limpiar_ventana()
    
    frame_principal = tk.Frame(ventana, bg="#d6eaf8")
    frame_principal.pack(fill="both", expand=True, padx=20, pady=20)

    # título
    titulo = tk.Label(
        frame_principal,
        text="GESTIÓN DE HORAS",
        font=("Segoe UI", 25, "bold"),
        bg="#d6eaf8",
        fg="#1a237e"
    )
    titulo.pack(pady=20)

    # Frame para botones
    frame_botones = tk.Frame(frame_principal, bg="#d6eaf8")
    frame_botones.pack(pady=20)

    # Botones de gestión de horas
    boton_registros = RoundedButton(
        frame_botones, 
        "Ver Registros Completos", 
        mostrar_registros_completos_gui,
        width=250,
        height=50,
        corner_radius=25,
        bg_color="#0d1dd4",
        hover_color="#111eb2",
        text_color="#d6eaf8"
    )
    boton_registros.pack(pady=10)

    boton_aprobar = RoundedButton(
        frame_botones, 
        "Revisar y Aprobar Horas", 
        mostrar_aprobar_horas_gui,
        width=250,
        height=50,
        corner_radius=25,
        bg_color="#0d1dd4",
        hover_color="#111eb2",
        text_color="#d6eaf8"
    )
    boton_aprobar.pack(pady=10)

    # Botón Volver
    boton_volver = RoundedButton(
        frame_botones, 
        "Volver", 
        mostrar_menu_coordinador,
        width=250,
        height=50,
        corner_radius=25,
        bg_color="#4fc3f7",
        hover_color="#29b6f6",
        text_color="#1a237e"
    )
    boton_volver.pack(pady=10)

# Función para mostrar gestión de usuarios (coordinador)
def mostrar_gestion_usuarios():
    limpiar_ventana()
    
    frame_principal = tk.Frame(ventana, bg="#d6eaf8")
    frame_principal.place(relx=0.5, rely=0.5, anchor="center")

    # título
    titulo = tk.Label(
        frame_principal,
        text="GESTIÓN DE USUARIOS",
        font=("Segoe UI", 25, "bold"),
        bg="#d6eaf8",
        fg="#1a237e"
    )
    titulo.pack(pady=30)

    # Frame para botones
    frame_botones = tk.Frame(frame_principal, bg="#d6eaf8")
    frame_botones.pack(pady=20)

    # Botones de gestión de usuarios
    boton_crear = RoundedButton(
        frame_botones, 
        "Crear Usuario", 
        mostrar_crear_usuario,
        width=250,
        height=50,
        corner_radius=25,
        bg_color="#0d1dd4",
        hover_color="#111eb2",
        text_color="#d6eaf8"
    )
    boton_crear.pack(pady=10)

    boton_eliminar = RoundedButton(
        frame_botones, 
        "Eliminar Usuario", 
        mostrar_eliminar_usuario,
        width=250,
        height=50,
        corner_radius=25,
        bg_color="#0d1dd4",
        hover_color="#111eb2",
        text_color="#d6eaf8"
    )
    boton_eliminar.pack(pady=10)

    # Botón Volver
    boton_volver = RoundedButton(
        frame_botones, 
        "Volver", 
        mostrar_menu_coordinador,
        width=250,
        height=50,
        corner_radius=25,
        bg_color="#4fc3f7",
        hover_color="#29b6f6",
        text_color="#1a237e"
    )
    boton_volver.pack(pady=10)

# Función para mostrar crear usuario
def mostrar_crear_usuario():
    limpiar_ventana()
    
    frame_principal = tk.Frame(ventana, bg="#d6eaf8")
    frame_principal.place(relx=0.5, rely=0.5, anchor="center")

    # título
    titulo = tk.Label(
        frame_principal,
        text="CREAR USUARIO",
        font=("Segoe UI", 25, "bold"),
        bg="#d6eaf8",
        fg="#1a237e"
    )
    titulo.pack(pady=20)

    # Frame para formulario
    frame_formulario = tk.Frame(frame_principal, bg="#d6eaf8")
    frame_formulario.pack(pady=20)

    # Tipo de usuario
    lbl_tipo = tk.Label(
        frame_formulario,
        text="Tipo de Usuario:",
        font=("Arial", 12, "bold"),
        bg="#d6eaf8",
        fg="#1a237e"
    )
    lbl_tipo.grid(row=0, column=0, padx=10, pady=10, sticky="w")
    
    tipo_var = tk.StringVar(value="Voluntario")
    combo_tipo = ttk.Combobox(
        frame_formulario,
        textvariable=tipo_var,
        values=["Coordinador", "Voluntario"],
        state="readonly",
        font=("Arial", 12),
        width=20
    )
    combo_tipo.grid(row=0, column=1, padx=10, pady=10)

    # Nombre completo
    lbl_nombre = tk.Label(
        frame_formulario,
        text="Nombre Completo:",
        font=("Arial", 12, "bold"),
        bg="#d6eaf8",
        fg="#1a237e"
    )
    lbl_nombre.grid(row=1, column=0, padx=10, pady=10, sticky="w")
    
    entry_nombre = tk.Entry(
        frame_formulario,
        font=("Arial", 12),
        width=25
    )
    entry_nombre.grid(row=1, column=1, padx=10, pady=10)

    # Contraseña
    lbl_password = tk.Label(
        frame_formulario,
        text="Contraseña:",
        font=("Arial", 12, "bold"),
        bg="#d6eaf8",
        fg="#1a237e"
    )
    lbl_password.grid(row=2, column=0, padx=10, pady=10, sticky="w")
    
    entry_password = tk.Entry(
        frame_formulario,
        font=("Arial", 12),
        width=25,
        show="*"
    )
    entry_password.grid(row=2, column=1, padx=10, pady=10)

    # Checkbox para mostrar contraseña
    mostrar_pass_var = tk.BooleanVar()
    checkbox_mostrar = tk.Checkbutton(
        frame_formulario,
        text="Mostrar contraseña",
        variable=mostrar_pass_var,
        command=lambda: toggle_password_visibility(entry_password, mostrar_pass_var),
        font=("Arial", 10),
        bg="#d6eaf8",
        fg="#1a237e",
        activebackground="#d6eaf8",
        activeforeground="#1a237e"
    )
    checkbox_mostrar.grid(row=3, column=1, padx=10, pady=5, sticky="w")

    def toggle_password_visibility(entry, var):
        if var.get():
            entry.config(show="")
        else:
            entry.config(show="*")

    def crear_usuario_gui():
        nombre = entry_nombre.get().strip().upper()
        password = entry_password.get()
        tipo = tipo_var.get()
        
        if not nombre or not password:
            messagebox.showerror("Error", "Por favor complete todos los campos")
            return
        
        # Crear usuario según la lógica del main
        if tipo == "Coordinador":
            usuario_generado = "COORD." + nombre.replace(" ", "_")
        else:
            usuario_generado = "VOL." + nombre.replace(" ", "_")
        
        nuevo_miembro = Miembro(usuario_generado, password, tipo, nombre)
        
        if guardar_usuario(nuevo_miembro):
            messagebox.showinfo("Éxito", f"Usuario {usuario_generado} creado correctamente")
            mostrar_gestion_usuarios()
        else:
            messagebox.showerror("Error", "No se pudo crear el usuario")

    # Frame para botones
    frame_botones = tk.Frame(frame_principal, bg="#d6eaf8")
    frame_botones.pack(pady=20)

    # Botón Crear
    boton_crear = RoundedButton(
        frame_botones, 
        "Crear Usuario", 
        crear_usuario_gui,
        width=200,
        height=50,
        corner_radius=25,
        bg_color="#0d1dd4",
        hover_color="#111eb2",
        text_color="#d6eaf8"
    )
    boton_crear.pack(pady=10)

    # Botón Volver
    boton_volver = RoundedButton(
        frame_botones, 
        "Volver", 
        mostrar_gestion_usuarios,
        width=200,
        height=50,
        corner_radius=25,
        bg_color="#4fc3f7",
        hover_color="#29b6f6",
        text_color="#1a237e"
    )
    boton_volver.pack(pady=10)

# Función para mostrar eliminar usuario
def mostrar_eliminar_usuario():
    limpiar_ventana()
    
    frame_principal = tk.Frame(ventana, bg="#d6eaf8")
    frame_principal.place(relx=0.5, rely=0.5, anchor="center")

    # título
    titulo = tk.Label(
        frame_principal,
        text="ELIMINAR USUARIO",
        font=("Segoe UI", 25, "bold"),
        bg="#d6eaf8",
        fg="#1a237e"
    )
    titulo.pack(pady=20)

    # Frame para formulario
    frame_formulario = tk.Frame(frame_principal, bg="#d6eaf8")
    frame_formulario.pack(pady=20)

    # Usuario a eliminar
    lbl_usuario = tk.Label(
        frame_formulario,
        text="Usuario a eliminar:",
        font=("Arial", 12, "bold"),
        bg="#d6eaf8",
        fg="#1a237e"
    )
    lbl_usuario.grid(row=0, column=0, padx=10, pady=10, sticky="w")
    
    entry_usuario = tk.Entry(
        frame_formulario,
        font=("Arial", 12),
        width=25
    )
    entry_usuario.grid(row=0, column=1, padx=10, pady=10)

    def eliminar_usuario_gui():
        usuario = entry_usuario.get().strip().upper()
        
        if not usuario:
            messagebox.showerror("Error", "Por favor ingrese un usuario")
            return
        
        datos = cargar_usuarios()
        usuario_encontrado = False
        
        # Buscar en coordinadores
        for coord in datos["Coordinadores"]:
            if coord["usuario"] == usuario:
                datos["Coordinadores"].remove(coord)
                usuario_encontrado = True
                break
        
        # Buscar en voluntarios
        if not usuario_encontrado:
            for vol in datos["Voluntarios"]:
                if vol["usuario"] == usuario:
                    datos["Voluntarios"].remove(vol)
                    usuario_encontrado = True
                    break
        
        if usuario_encontrado:
            with open("data/usuarios.json", "w", encoding='utf-8') as archivo:
                import json
                json.dump(datos, archivo, indent=4, ensure_ascii=False)
            messagebox.showinfo("Éxito", f"Usuario {usuario} eliminado correctamente")
            mostrar_gestion_usuarios()
        else:
            messagebox.showerror("Error", "Usuario no encontrado")

    # Frame para botones
    frame_botones = tk.Frame(frame_principal, bg="#d6eaf8")
    frame_botones.pack(pady=20)

    # Botón Eliminar
    boton_eliminar = RoundedButton(
        frame_botones, 
        "Eliminar Usuario", 
        eliminar_usuario_gui,
        width=200,
        height=50,
        corner_radius=25,
        bg_color="#d32f2f",
        hover_color="#b71c1c",
        text_color="#ffffff"
    )
    boton_eliminar.pack(pady=10)

    # Botón Volver
    boton_volver = RoundedButton(
        frame_botones, 
        "Volver", 
        mostrar_gestion_usuarios,
        width=200,
        height=50,
        corner_radius=25,
        bg_color="#4fc3f7",
        hover_color="#29b6f6",
        text_color="#1a237e"
    )
    boton_volver.pack(pady=10)

# Función para mostrar ingresar horas (voluntario)
def mostrar_ingresar_horas():
    limpiar_ventana()
    
    frame_principal = tk.Frame(ventana, bg="#d6eaf8")
    frame_principal.place(relx=0.5, rely=0.5, anchor="center")

    # título
    titulo = tk.Label(
        frame_principal,
        text="INGRESAR HORAS",
        font=("Segoe UI", 25, "bold"),
        bg="#d6eaf8",
        fg="#1a237e"
    )
    titulo.pack(pady=20)

    # Frame para formulario
    frame_formulario = tk.Frame(frame_principal, bg="#d6eaf8")
    frame_formulario.pack(pady=20)

    # Descripción
    lbl_descripcion = tk.Label(
        frame_formulario,
        text="Descripción:",
        font=("Arial", 12, "bold"),
        bg="#d6eaf8",
        fg="#1a237e"
    )
    lbl_descripcion.grid(row=0, column=0, padx=10, pady=10, sticky="w")
    
    entry_descripcion = tk.Entry(
        frame_formulario,
        font=("Arial", 12),
        width=25
    )
    entry_descripcion.grid(row=0, column=1, padx=10, pady=10)

    # Horas
    lbl_horas = tk.Label(
        frame_formulario,
        text="Horas:",
        font=("Arial", 12, "bold"),
        bg="#d6eaf8",
        fg="#1a237e"
    )
    lbl_horas.grid(row=1, column=0, padx=10, pady=10, sticky="w")
    
    entry_horas = tk.Entry(
        frame_formulario,
        font=("Arial", 12),
        width=25
    )
    entry_horas.grid(row=1, column=1, padx=10, pady=10)

    def ingresar_horas_gui():
        descripcion = entry_descripcion.get().strip()
        horas_texto = entry_horas.get().strip()
        
        if not descripcion or not horas_texto:
            messagebox.showerror("Error", "Por favor complete todos los campos")
            return
        
        try:
            horas = float(horas_texto)
            if horas <= 0:
                messagebox.showerror("Error", "Las horas deben ser positivas")
                return
            
            # Guardar horas
            horas_data = cargar_horas()
            nuevo_registro = {
                "usuario": usuario_actual,
                "horas": horas,
                "descripcion": descripcion,
                "estado": "pendiente"
            }
            
            horas_data["pendientes"].append(nuevo_registro)
            guardar_horas(horas_data)
            
            messagebox.showinfo("Éxito", f"{horas} horas ingresadas correctamente (pendientes de aprobación)")
            mostrar_menu_voluntario()
            
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese un número válido para las horas")

    # Frame para botones
    frame_botones = tk.Frame(frame_principal, bg="#d6eaf8")
    frame_botones.pack(pady=20)

    # Botón Ingresar
    boton_ingresar = RoundedButton(
        frame_botones, 
        "Ingresar Horas", 
        ingresar_horas_gui,
        width=200,
        height=50,
        corner_radius=25,
        bg_color="#0d1dd4",
        hover_color="#111eb2",
        text_color="#d6eaf8"
    )
    boton_ingresar.pack(pady=10)

    # Botón Volver
    boton_volver = RoundedButton(
        frame_botones, 
        "Volver", 
        mostrar_menu_voluntario,
        width=200,
        height=50,
        corner_radius=25,
        bg_color="#4fc3f7",
        hover_color="#29b6f6",
        text_color="#1a237e"
    )
    boton_volver.pack(pady=10)

# Función para mostrar horas aprobadas (voluntario)
def mostrar_mis_horas_aprobadas():
    limpiar_ventana()
    
    frame_principal = tk.Frame(ventana, bg="#d6eaf8")
    frame_principal.pack(fill="both", expand=True, padx=20, pady=20)

    # título
    titulo = tk.Label(
        frame_principal,
        text=f"MIS HORAS APROBADAS - {usuario_actual}",
        font=("Segoe UI", 20, "bold"),
        bg="#d6eaf8",
        fg="#1a237e"
    )
    titulo.pack(pady=20)

    # Frame para lista
    frame_lista = tk.Frame(frame_principal, bg="#d6eaf8")
    frame_lista.pack(fill="both", expand=True, pady=10)

    # Crear texto con scroll
    text_frame = tk.Frame(frame_lista, bg="#d6eaf8")
    text_frame.pack(fill="both", expand=True)

    scrollbar = tk.Scrollbar(text_frame)
    scrollbar.pack(side="right", fill="y")

    text_widget = tk.Text(
        text_frame,
        wrap="word",
        yscrollcommand=scrollbar.set,
        font=("Arial", 11),
        bg="white",
        padx=10,
        pady=10
    )
    text_widget.pack(side="left", fill="both", expand=True)
    scrollbar.config(command=text_widget.yview)

    # Cargar y mostrar horas
    horas_data = cargar_horas()
    mis_horas = [registro for registro in horas_data["aprobadas"] if registro["usuario"] == usuario_actual]
    
    if not mis_horas:
        text_widget.insert("end", "No tienes horas aprobadas")
    else:
        total_horas = 0
        for i, registro in enumerate(mis_horas, 1):
            text_widget.insert("end", f"Registro {i}\n")
            text_widget.insert("end", f"   Descripción: {registro['descripcion']}\n")
            text_widget.insert("end", f"   Horas: {registro['horas']}\n")
            text_widget.insert("end", "-" * 40 + "\n\n")
            total_horas += registro['horas']
        
        text_widget.insert("end", f"\nTOTAL DE HORAS APROBADAS: {total_horas}\n")
    
    text_widget.config(state="disabled")

    # Frame para botones
    frame_botones = tk.Frame(frame_principal, bg="#d6eaf8")
    frame_botones.pack(pady=20)

    # Botón Volver
    boton_volver = RoundedButton(
        frame_botones, 
        "Volver", 
        mostrar_menu_voluntario,
        width=200,
        height=50,
        corner_radius=25,
        bg_color="#4fc3f7",
        hover_color="#29b6f6",
        text_color="#1a237e"
    )
    boton_volver.pack(pady=10)

# Función para mostrar registros completos (coordinador)
def mostrar_registros_completos_gui():
    limpiar_ventana()
    
    frame_principal = tk.Frame(ventana, bg="#d6eaf8")
    frame_principal.pack(fill="both", expand=True, padx=20, pady=20)

    # título
    titulo = tk.Label(
        frame_principal,
        text="REGISTROS COMPLETOS DE VOLUNTARIOS",
        font=("Segoe UI", 20, "bold"),
        bg="#d6eaf8",
        fg="#1a237e"
    )
    titulo.pack(pady=20)

    # Frame para lista
    frame_lista = tk.Frame(frame_principal, bg="#d6eaf8")
    frame_lista.pack(fill="both", expand=True, pady=10)

    # Crear texto con scroll
    text_frame = tk.Frame(frame_lista, bg="#d6eaf8")
    text_frame.pack(fill="both", expand=True)

    scrollbar = tk.Scrollbar(text_frame)
    scrollbar.pack(side="right", fill="y")

    text_widget = tk.Text(
        text_frame,
        wrap="word",
        yscrollcommand=scrollbar.set,
        font=("Arial", 11),
        bg="white",
        padx=10,
        pady=10
    )
    text_widget.pack(side="left", fill="both", expand=True)
    scrollbar.config(command=text_widget.yview)

    # Cargar y mostrar registros
    datos_usuarios = cargar_usuarios()
    datos_horas = cargar_horas()
    voluntarios = datos_usuarios.get("Voluntarios", [])
    
    if not voluntarios:
        text_widget.insert("end", "No hay voluntarios registrados en el sistema.")
    else:
        for i, voluntario in enumerate(voluntarios, 1):
            usuario = voluntario["usuario"]
            nombre = voluntario.get("nombre", "N/A")
            
            # Calcula horas pendientes y aprobadas
            horas_pendientes = sum(reg["horas"] for reg in datos_horas["pendientes"] if reg["usuario"] == usuario)
            horas_aprobadas = sum(reg["horas"] for reg in datos_horas["aprobadas"] if reg["usuario"] == usuario)
            
            text_widget.insert("end", f"Voluntario {i}\n")
            text_widget.insert("end", f"Usuario: {usuario}\n")
            text_widget.insert("end", f"Nombre: {nombre}\n")
            text_widget.insert("end", f"Horas pendientes por aprobar: {horas_pendientes}\n")
            text_widget.insert("end", f"Horas registradas/aprobadas: {horas_aprobadas}\n")
            text_widget.insert("end", "-" * 50 + "\n\n")
        
        text_widget.insert("end", f"\nTotal de voluntarios: {len(voluntarios)}")
    
    text_widget.config(state="disabled")

    # Frame para botones
    frame_botones = tk.Frame(frame_principal, bg="#d6eaf8")
    frame_botones.pack(pady=20)

    # Botón Volver
    boton_volver = RoundedButton(
        frame_botones, 
        "Volver", 
        mostrar_gestion_horas,
        width=200,
        height=50,
        corner_radius=25,
        bg_color="#4fc3f7",
        hover_color="#29b6f6",
        text_color="#1a237e"
    )
    boton_volver.pack(pady=10)

# Función para mostrar aprobar horas (coordinador)
def mostrar_aprobar_horas_gui():
    limpiar_ventana()
    
    frame_principal = tk.Frame(ventana, bg="#d6eaf8")
    frame_principal.pack(fill="both", expand=True, padx=20, pady=20)

    # título
    titulo = tk.Label(
        frame_principal,
        text="APROBAR HORAS PENDIENTES",
        font=("Segoe UI", 20, "bold"),
        bg="#d6eaf8",
        fg="#1a237e"
    )
    titulo.pack(pady=20)

    # Frame para lista
    frame_lista = tk.Frame(frame_principal, bg="#d6eaf8")
    frame_lista.pack(fill="both", expand=True, pady=10)

    # Crear texto con scroll
    text_frame = tk.Frame(frame_lista, bg="#d6eaf8")
    text_frame.pack(fill="both", expand=True)

    scrollbar = tk.Scrollbar(text_frame)
    scrollbar.pack(side="right", fill="y")

    text_widget = tk.Text(
        text_frame,
        wrap="word",
        yscrollcommand=scrollbar.set,
        font=("Arial", 11),
        bg="white",
        padx=10,
        pady=10
    )
    text_widget.pack(side="left", fill="both", expand=True)
    scrollbar.config(command=text_widget.yview)

    # Cargar horas pendientes
    horas_data = cargar_horas()
    pendientes = horas_data["pendientes"]
    
    if not pendientes:
        text_widget.insert("end", "No hay horas pendientes por revisar")
    else:
        for i, registro in enumerate(pendientes, 1):
            text_widget.insert("end", f"Registro {i}\n")
            text_widget.insert("end", f"Usuario: {registro['usuario']}\n")
            text_widget.insert("end", f"Descripción: {registro['descripcion']}\n")
            text_widget.insert("end", f"Horas: {registro['horas']}\n")
            text_widget.insert("end", f"Estado: {registro['estado']}\n")
            text_widget.insert("end", "-" * 50 + "\n\n")
    
    text_widget.config(state="disabled")

    # Frame para formulario de aprobación
    if pendientes:
        frame_aprobacion = tk.Frame(frame_principal, bg="#d6eaf8")
        frame_aprobacion.pack(pady=20)

        lbl_seleccion = tk.Label(
            frame_aprobacion,
            text="Número del registro a aprobar:",
            font=("Arial", 12, "bold"),
            bg="#d6eaf8",
            fg="#1a237e"
        )
        lbl_seleccion.grid(row=0, column=0, padx=10, pady=10)

        entry_seleccion = tk.Entry(
            frame_aprobacion,
            font=("Arial", 12),
            width=10
        )
        entry_seleccion.grid(row=0, column=1, padx=10, pady=10)

        def aprobar_horas_gui():
            try:
                seleccion = int(entry_seleccion.get())
                if 1 <= seleccion <= len(pendientes):
                    registro = pendientes[seleccion - 1]
                    
                    confirmar = messagebox.askyesno(
                        "Confirmar Aprobación",
                        f"¿Aprobar horas de {registro['usuario']}?\n"
                        f"Horas: {registro['horas']}\n"
                        f"Descripción: {registro['descripcion']}"
                    )
                    
                    if confirmar:
                        registro["estado"] = "aprobada"
                        horas_data["aprobadas"].append(registro)
                        horas_data["pendientes"].pop(seleccion - 1)
                        guardar_horas(horas_data)
                        messagebox.showinfo("Éxito", "Horas aprobadas correctamente ✓")
                        mostrar_aprobar_horas_gui()
                else:
                    messagebox.showerror("Error", "Número de registro no válido")
            except ValueError:
                messagebox.showerror("Error", "Por favor ingrese un número válido")

        boton_aprobar = RoundedButton(
            frame_aprobacion, 
            "Aprobar Horas", 
            aprobar_horas_gui,
            width=150,
            height=40,
            corner_radius=20,
            bg_color="#388e3c",
            hover_color="#2e7d32",
            text_color="#ffffff"
        )
        boton_aprobar.grid(row=0, column=2, padx=10, pady=10)

    # Frame para botones
    frame_botones = tk.Frame(frame_principal, bg="#d6eaf8")
    frame_botones.pack(pady=20)

    # Botón Volver
    boton_volver = RoundedButton(
        frame_botones, 
        "Volver", 
        mostrar_gestion_horas,
        width=200,
        height=50,
        corner_radius=25,
        bg_color="#4fc3f7",
        hover_color="#29b6f6",
        text_color="#1a237e"
    )
    boton_volver.pack(pady=10)

# Función para cerrar sesión
def cerrar_sesion():
    global usuario_actual, rol_actual
    usuario_actual = None
    rol_actual = None
    mostrar_login()

# Función para limpiar la ventana
def limpiar_ventana():
    for widget in ventana.winfo_children():
        widget.destroy()

# Iniciar la aplicación
mostrar_login()

# Iniciar bucle principal
ventana.mainloop()