import json
import os 

RUTA_DATA = "data"
RUTA_USUARIOS = os.path.join(RUTA_DATA, "usuarios.json")
RUTA_HORAS = os.path.join(RUTA_DATA, "horas.json")


def crear_coordinador_por_defecto():
    """Crea un coordinador por defecto si no existe ninguno"""
    if not os.path.exists(RUTA_USUARIOS):  # CAMBIADO (borrar luego xd)
        # Si el archivo no existe, crear estructura básica
        datos = {
            "Coordinadores": [],
            "Voluntarios": []
        }
        with open(RUTA_USUARIOS, "w", encoding='utf-8') as archivo:  # CAMBIADO
            json.dump(datos, archivo, indent=4, ensure_ascii=False)
    
    # Cargar datos actuales
    with open(RUTA_USUARIOS, "r", encoding='utf-8') as archivo:  # CAMBIADO
        try:
            datos = json.load(archivo)
        except json.JSONDecodeError:
            datos = {"Coordinadores": [], "Voluntarios": []}
    
    # Verificar si ya existe algún coordinador
    if not datos.get("Coordinadores", []):
        # Crear coordinador por defecto
        usuario_default = "COORD.ADMIN"
        contraseña_default = "admin123"
        
        nuevo_coordinador = {
            "usuario": usuario_default,
            "contraseña": contraseña_default
        }
        
        if "Coordinadores" not in datos:
            datos["Coordinadores"] = []
        datos["Coordinadores"].append(nuevo_coordinador)
        
        with open(RUTA_USUARIOS, "w", encoding='utf-8') as archivo:  # CAMBIADO
            json.dump(datos, archivo, indent=4, ensure_ascii=False)
        
        print("=" * 50)
        print("¡COORDINADOR POR DEFECTO CREADO!")
        print("Usuario: COORD.ADMIN")
        print("Contraseña: admin123")
        print("=" * 50)
        print("Usa estas credenciales para acceder por primera vez")
        input("Presione Enter para continuar...")
        os.system('cls')

class Miembro:
    def __init__(self, usuario, contraseña, rol):
        self.usuario = usuario
        self.contraseña = contraseña
        self.rol = rol
        
def crear_usuario():
    while True:
        funcion = "CREAR USUARIO"
        print("-" * len(funcion) + "\n" + funcion + "\n" + "-" * len(funcion))
        print("Seleccione el tipo de usuario a crear:")
        print("1. Coordinador")
        print("2. Voluntario")
        print("\n3. << Atrás")
        
        opcion = input("\nElija una opción: ")
        
        if opcion == "3":
            os.system('cls')
            print("\nVolviendo al menú principal... \n(Presione Enter para continuar)")
            return None
        elif opcion == "1":
            rol = "Coordinador"
            break
        elif opcion == "2":
            rol = "Voluntario"
            break
        else:
            print("Opción no válida. Por favor, seleccione 1, 2 o 3.")
            
    os.system('cls')
    print(f"\nCrear {rol}:")
    nombre_completo = input("Ingrese un nombre y un apellido: ").upper()
    

    if rol == "Coordinador":
        usuario_generado = "COORD." + nombre_completo.replace(" ", "_")
    else:
        usuario_generado = "VOL." + nombre_completo.replace(" ", "_")
    
    contraseña = input("Cree una contraseña: ")
    
    nuevo_miembro = Miembro(usuario_generado, contraseña, rol)
    
    print(f"\nUsuario {rol} creado correctamente. Su nombre de usuario es: {usuario_generado}")
    return nuevo_miembro


def guardar_usuario(miembro):  
    if miembro is None:
        return False
        
    if os.path.exists(RUTA_USUARIOS):  # CAMBIADO
        with open(RUTA_USUARIOS, "r", encoding='utf-8') as archivo:  # CAMBIADO
            try:
                datos = json.load(archivo)
            except json.JSONDecodeError:
                datos = {
                    "Coordinadores": [],  
                    "Voluntarios": []
                }
    else:
        datos = {
            "Coordinadores": [],  
            "Voluntarios": []
        }
    
    usuario_existe = False
    for coord in datos.get("Coordinadores", []):  
        if coord["usuario"] == miembro.usuario:
            usuario_existe = True
            break
    
    if not usuario_existe:
        for vol in datos.get("Voluntarios", []):
            if vol["usuario"] == miembro.usuario:
                usuario_existe = True
                break
        
    if usuario_existe:
        print("Este usuario ya existe")
        return False
     
    nuevo_usuario = {
        "usuario": miembro.usuario,
        "contraseña": miembro.contraseña
    }
    
    if miembro.rol == "Coordinador":
        if "Coordinadores" not in datos:
            datos["Coordinadores"] = []
        datos["Coordinadores"].append(nuevo_usuario)
    else:
        if "Voluntarios" not in datos:
            datos["Voluntarios"] = []
        datos["Voluntarios"].append(nuevo_usuario)
        
    with open(RUTA_USUARIOS, "w", encoding='utf-8') as archivo:  # CAMBIADO
        json.dump(datos, archivo, indent=4, ensure_ascii=False)
    
    print(f"Usuario {miembro.usuario} guardado como {miembro.rol}")
    return True

def cargar_usuarios():
    if os.path.exists(RUTA_USUARIOS):  # CAMBIADO
        with open(RUTA_USUARIOS, "r", encoding='utf-8') as archivo:  # CAMBIADO
            try:
                datos = json.load(archivo)
                if "Coordinadores" not in datos:
                    datos["Coordinadores"] = []
                if "Voluntarios" not in datos:
                    datos["Voluntarios"] = []
                return datos
            except json.JSONDecodeError:
                return {"Coordinadores": [], "Voluntarios": []}
    return {"Coordinadores": [], "Voluntarios": []}

def cargar_horas():
    if os.path.exists(RUTA_HORAS):  # CAMBIADO
        with open(RUTA_HORAS, "r", encoding='utf-8') as archivo:  # CAMBIADO
            try:
                datos = json.load(archivo)
                if "pendientes" not in datos:
                    datos["pendientes"] = []
                if "aprobadas" not in datos:
                    datos["aprobadas"] = []
                return datos
            except json.JSONDecodeError:
                return {"pendientes": [], "aprobadas": []}
    return {"pendientes": [], "aprobadas": []}

def guardar_horas(horas_data):
    with open(RUTA_HORAS, "w", encoding='utf-8') as archivo:  # CAMBIADO
        json.dump(horas_data, archivo, indent=4, ensure_ascii=False)

def ingresar_horas(usuario_actual):
    print("Ingresar horas")
    try:
        horas = int(input("Ingrese la cantidad de horas: "))
        if horas <= 0:
            print("Las horas deben ser positivas")
            return
        
        descripcion = input("Descripcion de la actividad: ")
        
        horas_data = cargar_horas()
        nuevo_registro = {
            "usuario": usuario_actual,
            "horas": horas,
            "descripcion": descripcion,
            "estado": "pendiente"
        }
        
        horas_data["pendientes"].append(nuevo_registro)
        guardar_horas(horas_data)
        print(f"{horas} horas ingresadas correctamente (pendientes de aprobación)")
        
    except ValueError:
        print("Por favor ingrese un número válido")

def ver_mis_horas_aprobadas(usuario_actual):
    horas_data = cargar_horas()
    
    mis_horas = [registro for registro in horas_data["aprobadas"] if registro["usuario"] == usuario_actual]
    if not mis_horas:
        print("No tienes horas aprobadas")
        return
    
    print(f"Horas aprobadas de {usuario_actual}")
    total_horas = 0
    for i, registro in enumerate(mis_horas, 1):
        print(f"{i}. Horas: {registro['horas']}")
        print(f"   Descripcion: {registro['descripcion']}")
        total_horas += registro['horas']
    
    print(f"Total de tus horas aprobadas: {total_horas}")

def revisar_horas_pendientes():
    horas_data = cargar_horas()
    
    if not horas_data["pendientes"]:
        print("No hay horas pendientes por revisar")
        return
    
    print("Horas pendientes de aprobación")
    for i, registro in enumerate(horas_data["pendientes"], 1):
        print(f"{i}. Usuario: {registro['usuario']}")
        print(f"   Horas: {registro['horas']}")
        print(f"   Descripción: {registro['descripcion']}")
    
    try:
        seleccion = int(input("Seleccione el numero de horas a revisar (0 para cancelar): "))
        if seleccion == 0:
            return
        
        if 1 <= seleccion <= len(horas_data["pendientes"]):
            registro = horas_data["pendientes"][seleccion - 1]
            
            print(f"Revisando horas de: {registro['usuario']}")
            print(f"Horas: {registro['horas']}")
            print(f"Descripción: {registro['descripcion']}")
            
            print("1. Aprobar horas")
            print("2. Rechazar horas")
            print("3. Volver")
            
            opc = input("Elija una opcion: ")
            
            if opc == "1":
                horas_data["aprobadas"].append(registro)
                horas_data["pendientes"].pop(seleccion - 1)
                guardar_horas(horas_data)
                print("Horas aprobadas correctamente")
            
            elif opc == "2":
                horas_data["pendientes"].pop(seleccion - 1)
                guardar_horas(horas_data)
                print("Horas rechazadas")
                
    except ValueError:
        print("Por favor ingrese un número válido")

def ver_horas_aprobadas():
    horas_data = cargar_horas()
    
    if not horas_data["aprobadas"]:  
        print("No hay horas aprobadas")
        return
    
    print("Horas aprobadas")
    total_horas = 0
    for i, registro in enumerate(horas_data["aprobadas"], 1):
        print(f"{i}. Usuario: {registro['usuario']}")
        print(f"   Horas: {registro['horas']}")
        print(f"   Descripción: {registro['descripcion']}")
        total_horas += registro['horas']
        
    print(f"Total de horas aprobadas: {total_horas}")

def menu_de_voluntarios(usuario_actual):
    while True:
        os.system('cls')
        print(f"Bienvenido al Menu de voluntarios {usuario_actual}")
        print("1. Ingresar Horas")
        print("2. Ver mis horas aprobadas")
        print("3. Cerrar sesión")
        opc = input("Eliga una opcion: ")  
        
        if opc == "1":
            ingresar_horas(usuario_actual)
        elif opc == "2":
            ver_mis_horas_aprobadas(usuario_actual)
        elif opc == "3":
            print("Cerrando sesión...")
            break
        else:
            print("Opción no válida")
        
        input("Presione Enter para continuar...")

def menu_de_coordinador(usuario_actual):
    while True:
        os.system('cls')
        print(f"Bienvenido al Menu de Coordinadores ({usuario_actual})")
        print("1. Revisar horas pendientes")
        print("2. Ver horas aprobadas")
        print("3. Crear Usuario") 
        print("4. Eliminar Usuario")  
        print("5. Cerrar sesión")  
        opc = input("Eliga una opcion: ")  
        
        if opc == "1":
            revisar_horas_pendientes()
        elif opc == "2":
            ver_horas_aprobadas()
        elif opc == "3":  
            nuevo_miembro = crear_usuario()
            if nuevo_miembro:
                guardar_usuario(nuevo_miembro)
        elif opc == "4":  
            eliminar_usuario()
        elif opc == "5":  
            print("Cerrando sesión...")
            break
        else:
            print("Opción no válida")
        
        input("Presione Enter para continuar")

def iniciar_sesión():
    funcion = "INICIAR SESIÓN"
    print("-" * len(funcion) + "\n" + funcion + "\n" + "-" * len(funcion))
    
    cusuario = input("Ingrese su nombre de usuario: ").upper()
    ccontraseña = input("Ingrese su Contraseña: ")
    datos = cargar_usuarios()
    
    for coordinador in datos["Coordinadores"]:
        if coordinador["usuario"] == cusuario and coordinador["contraseña"] == ccontraseña:
            print(f"Iniciaste sesion como coordinador {cusuario}")
            input("Presione Enter para continuar...")
            menu_de_coordinador(cusuario)
            return {"usuario": cusuario, "rol": "coordinador"}
        
    for voluntario in datos["Voluntarios"]:
        if voluntario["usuario"] == cusuario and voluntario["contraseña"] == ccontraseña:
            print(f"Iniciaste sesion como voluntario {cusuario}")
            input("Presione Enter para continuar...")
            menu_de_voluntarios(cusuario)
            return {"usuario": cusuario, "rol": "voluntario"}
        
    print("Usuario o contraseña incorrectos")
    input("Presione Enter para continuar...")
    return None

def eliminar_usuario():
    funcion = "ELIMINAR USUARIO"
    print("-" * len(funcion) + "\n" + funcion + "\n" + "-" * len(funcion))
    cusuario = input("Ingrese el nombre de usuario a eliminar: ").upper()
    datos = cargar_usuarios()
    
    for coord in datos["Coordinadores"]:
        if coord["usuario"] == cusuario:
            datos["Coordinadores"].remove(coord)
            guardar_usuario(Miembro(cusuario, "", "Coordinador"))
            print(f"Usuario {cusuario} eliminado correctamente")
            return
    
    for vol in datos["Voluntarios"]:
        if vol["usuario"] == cusuario:
            datos["Voluntarios"].remove(vol)
            guardar_usuario(Miembro(cusuario, "", "Voluntario"))
            print(f"Usuario {cusuario} eliminado correctamente")
            return
    
    print("Usuario no encontrado")



while True:
    os.system('cls')
    funcion = "MENU PRINCIPAL"
    print("-" * len(funcion) + "\n" + funcion + "\n" + "-" * len(funcion))
    crear_coordinador_por_defecto()  
    print("1. Iniciar Sesión")  
    print("2. Salir")  
    opcion = input("\nElija una opcion: ")

    if opcion == "1": 
        os.system('cls')
        iniciar_sesión()
    
    elif opcion == "2": 
        os.system('cls')
        print("¡Hasta pronto!")
        break
    
    else:
        os.system('cls')
        print("Opcion no válida. Por favor, elija una opción válida.")
        
    input() 