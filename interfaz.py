import tkinter as tk
from tkinter import messagebox
from main import iniciar_sesión

# VENTANA PRINCIPAL (loguin)
ventana = tk.Tk()
ventana.title("Registro de Horas - ☆*.Guatemalans Can Lead･ﾟ✧")
ventana.geometry("800x500")
ventana.config(bg="#d6eaf8")

# Cerrar el programa:
def salir():
    confirmar = messagebox.askyesno("Salir", "¿Salir del Registro de Horas?")
    if confirmar:
        ventana.destroy()

# Frame centrar contenido
frame_principal = tk.Frame(ventana, bg="#d6eaf8")
frame_principal.place(relx=0.5, rely=0.5, anchor="center")

# título
titulo = tk.Label(
    frame_principal,
    text="REGISTRO DE HORAS",
    font=("Segoe UI", 35, "bold"),
    bg="#d6eaf8",
    fg="#1a237e"  # Azul marino
)
titulo.pack(pady=40)

# Botones redondeados de iniciar sesión y salir (Ya funciona :D)
# Frame para los botones
frame_botones = tk.Frame(frame_principal, bg="#d6eaf8")
frame_botones.pack(pady=20)

#  Clase para botones redondeados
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

# Botones: 
# Iniciar Sesión
boton_iniciar = RoundedButton(
    frame_botones, 
    "Iniciar Sesión", 
    iniciar_sesión,
    width=220,
    height=55,
    corner_radius=27,
    bg_color="#0d1dd4",        # Color principal del botón
    hover_color="#111eb2",     # Color al mover el cursor sobre el botón (un poco más oscuro)
    text_color="#d6eaf8"       # color texto
)
boton_iniciar.pack(pady=15)

# Salir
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

# Iniciar bucle principal
ventana.mainloop()


# INTERFAZ RESTO DEL PROGRAMA
# ...