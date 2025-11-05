import json # <<< importa la libreria json
import os # <<< 

RUTA_DATA = "data"
RUTA_USUARIOS = os.path.join(RUTA_DATA, "usuarios.json") # <<< importa usuarios.json de la carpeta data
RUTA_HORAS = os.path.join(RUTA_DATA, "horas.json") # <<< importa horas.json de la carpeta data


if not os.path.exists(RUTA_DATA):  # <<< Crea carpeta data si no existe
    os.makedirs(RUTA_DATA)

def crear_coordinador_por_defecto():
    """Crea un coordinador por defecto si no existe ninguno"""
    if not os.path.exists(RUTA_USUARIOS):
        
        datos = {
            "Coordinadores": [],
            "Voluntarios": []
        }
        with open(RUTA_USUARIOS, "w", encoding='utf-8') as archivo:
            json.dump(datos, archivo, indent=4, ensure_ascii=False)
    
    
    with open(RUTA_USUARIOS, "r", encoding='utf-8') as archivo:
        try:
            datos = json.load(archivo)
        except json.JSONDecodeError:
            datos = {"Coordinadores": [], "Voluntarios": []}
    
    
    if not datos.get("Coordinadores", []):
        
        usuario_default = "COORD.ADMIN"
        contraseña_default = "admin123"
        
        nuevo_coordinador = {
            "usuario": usuario_default,
            "contraseña": contraseña_default,
            "nombre": "ADMINISTRADOR"  
        }
        
        if "Coordinadores" not in datos:
            datos["Coordinadores"] = []
        datos["Coordinadores"].append(nuevo_coordinador)
        
        with open(RUTA_USUARIOS, "w", encoding='utf-8') as archivo:
            json.dump(datos, archivo, indent=4, ensure_ascii=False)
        
        print("=" * 50)
        print("¡COORDINADOR POR DEFECTO CREADO!")
        print("Usuario: COORD.ADMIN")
        print("Contraseña: admin123")
        print("=" * 50)
        print("Use este usuario y contraseña para acceder por primera vez y crear sus propios usuarios")
        print("Si lo desea, puede descartar este usuario y contraseña después de crear uno propio.")
        input("Presione Enter para continuar...")
        os.system('cls')

class Miembro:
    def __init__(self, usuario, contraseña, rol, nombre):  
        self.usuario = usuario
        self.contraseña = contraseña
        self.rol = rol
        self.nombre = nombre 
        
def crear_usuario():
    os.system('cls')
    while True:
        titulo = "CREAR USUARIO"
        print("\n" + "=" * 60)
        print(f"                      {titulo}")
        print("=" * 60)
        print("Seleccione el tipo de usuario a crear:")
        print("1. Coordinador")
        print("2. Voluntario")
        print("\n3. << Atrás")
        print("=" * 60)
        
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
    titulo = f"CREAR {rol}"
    print("\n" + "=" * 60)
    print(f"                    {titulo}")
    print("=" * 60)
    nombre_completo = input("Ingrese un nombre y un apellido: ").upper()
    

    if rol == "Coordinador":
        usuario_generado = "COORD." + nombre_completo.replace(" ", "_")
    else:
        usuario_generado = "VOL." + nombre_completo.replace(" ", "_")
    
    contraseña = input("Cree una contraseña: ")
    
    nuevo_miembro = Miembro(usuario_generado, contraseña, rol, nombre_completo)  
    print(f"\nUsuario {rol} creado correctamente. Su nombre de usuario es: {usuario_generado}")
    return nuevo_miembro


def guardar_usuario(miembro):  
    if miembro is None:
        return False
        
    if os.path.exists(RUTA_USUARIOS):
        with open(RUTA_USUARIOS, "r", encoding='utf-8') as archivo:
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
        "contraseña": miembro.contraseña,
        "nombre": miembro.nombre  
    }
    
    if miembro.rol == "Coordinador":
        if "Coordinadores" not in datos:
            datos["Coordinadores"] = []
        datos["Coordinadores"].append(nuevo_usuario)
    else:
        if "Voluntarios" not in datos:
            datos["Voluntarios"] = []
        datos["Voluntarios"].append(nuevo_usuario)
        
    with open(RUTA_USUARIOS, "w", encoding='utf-8') as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)
    
    print(f"Usuario {miembro.usuario} guardado como {miembro.rol}")
    return True

def cargar_usuarios():
    if os.path.exists(RUTA_USUARIOS):
        with open(RUTA_USUARIOS, "r", encoding='utf-8') as archivo:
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
    if os.path.exists(RUTA_HORAS):
        with open(RUTA_HORAS, "r", encoding='utf-8') as archivo:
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
    with open(RUTA_HORAS, "w", encoding='utf-8') as archivo:
        json.dump(horas_data, archivo, indent=4, ensure_ascii=False)

def ingresar_horas(usuario_actual):
    titulo = "INGRESAR HORAS DE VOLUNTARIADO"
    print("\n" + "=" * 60)
    print(f"             {titulo}")
    print("=" * 60)
    try:
        
        descripcion = input("Ingrese una breve descripción de la actividad realizada: ")
        
        horas = float(input("Ingrese la cantidad de horas: "))
        if horas <= 0:
            print("Las horas deben ser positivas")
            return
        
        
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
    
    titulo = f"HORAS APROBADAS - {usuario_actual}"
    print("\n" + "=" * 60)
    print(f"             {titulo}")
    print("=" * 60)
    total_horas = 0
    for i, registro in enumerate(mis_horas, 1):
        print(f"   Descripcion: {registro['descripcion']}")
        print(f"{i}. Horas: {registro['horas']}")
        total_horas += registro['horas']
    
    print(f"Total de tus horas aprobadas: {total_horas}")



def mostrar_registros_completos():
    """Muestra todos los voluntarios con sus horas pendientes y aprobadas"""
    datos_usuarios = cargar_usuarios()
    datos_horas = cargar_horas()
    
    voluntarios = datos_usuarios.get("Voluntarios", [])
    
    if not voluntarios:
        print("No hay voluntarios registrados en el sistema.")
        return
    
    print("\n" + "=" * 60)
    print("           REGISTROS COMPLETOS DE VOLUNTARIOS")
    print("=" * 60)
    
    for i, voluntario in enumerate(voluntarios, 1):
        usuario = voluntario["usuario"]
        nombre = voluntario.get("nombre", "N/A")
        
        # Calcula horas pendientes y aprobadas
        horas_pendientes = sum(reg["horas"] for reg in datos_horas["pendientes"] if reg["usuario"] == usuario)
        horas_aprobadas = sum(reg["horas"] for reg in datos_horas["aprobadas"] if reg["usuario"] == usuario)
        
        print(f"\nVoluntario {i}")
        print(f"Usuario: {usuario}")
        print(f"Nombre: {nombre}")
        print(f"Horas pendientes por aprobar: {horas_pendientes}")
        print(f"Horas registradas/aprobadas: {horas_aprobadas}")
        print("-" * 40)
    
    print(f"\nTotal de voluntarios: {len(voluntarios)}")
    input("\nPresione Enter para continuar...")

def revisar_y_aprobar_horas():
    """Revisa y aprueba horas pendientes"""
    horas_data = cargar_horas()
    
    if not horas_data["pendientes"]:
        print("No hay horas pendientes por revisar")
        input("Presione Enter para continuar...")
        return
    
    print("\n" + "=" * 60)
    print("           HORAS PENDIENTES DE APROBACIÓN")
    print("=" * 60)
    
    for i, registro in enumerate(horas_data["pendientes"], 1):
        print(f"\nRegistro {i}")
        print(f"Usuario: {registro['usuario']}")
        print(f"Descripción: {registro['descripcion']}")
        print(f"Horas: {registro['horas']}")
        print(f"Estado: {registro['estado']}")
        print("-" * 40)
    
    try:
        seleccion = int(input("\nSeleccione el número del registro a aprobar (0 para cancelar): "))
        if seleccion == 0:
            return
        
        if 1 <= seleccion <= len(horas_data["pendientes"]):
            registro = horas_data["pendientes"][seleccion - 1]
            
            print(f"\n¿Aprobar horas de {registro['usuario']}?")
            print(f"Horas: {registro['horas']}")
            print(f"Descripción: {registro['descripcion']}")
            
            confirmar = input("¿Confirmar aprobación? \n 1. Aceptar \n 2. Cancelar \n\n Seleccione: ").lower()
            
            if confirmar == '1':
                
                registro["estado"] = "aprobada"
                horas_data["aprobadas"].append(registro)
                horas_data["pendientes"].pop(seleccion - 1)
                guardar_horas(horas_data)
                print("Horas aprobadas correctamente ✓ ")
            else:
                print("Aprobación cancelada ✗ ")
        else:
            print("Número de registro no válido")
            
    except ValueError:
        print("Por favor ingrese un número válido")
    
    input("Presione Enter para continuar...")

def gestionar_horas():
    """Menú principal para gestión de horas"""
    while True:
        os.system('cls')
        titulo = "GESTIÓN DE HORAS DE VOLUNTARIOS"
        print("\n" + "=" * 60)
        print(f"             {titulo}")
        print("=" * 60)
        print("1. Ver registros completos de todos los voluntarios")
        print("2. Revisar y aprobar horas pendientes")
        print("3. <<< Volver")
        print("=" * 60)
        
        opcion = input("\nElija una opción: ")
        
        if opcion == "1":
            os.system('cls')
            mostrar_registros_completos()
        elif opcion == "2":
            os.system('cls')
            revisar_y_aprobar_horas()
        elif opcion == "3":
            print("Volviendo al menú principal...")
            break
        else:
            print("Opción no válida. Por favor, seleccione 1, 2 o 3.")
            input("Presione Enter para continuar...")

# Menú de gestión de usuarios (exclusivo para coordinadores)

def gestionar_usuarios():
    """Menú para gestión de usuarios"""
    while True:
        os.system('cls')
        titulo = "GESTIÓN DE USUARIOS"
        print("\n" + "=" * 60)
        print(f"                  {titulo}")
        print("=" * 60)
        print("1. Crear Usuario")
        print("2. Eliminar Usuario")
        print("3. <<< Volver")
        print("=" * 60)
        
        opcion = input("\nElija una opción: ")
        
        if opcion == "1":
            os.system('cls')
            nuevo_miembro = crear_usuario()
            if nuevo_miembro:
                guardar_usuario(nuevo_miembro)
                input("Presione Enter para continuar...")
        elif opcion == "2":
            os.system('cls')
            eliminar_usuario()
            input("Presione Enter para continuar...")
        elif opcion == "3":
            os.system('cls')
            print("Volviendo al menú principal...")
            break
        else:
            print("Opción no válida. Por favor, seleccione 1, 2 o 3.")
            input("Presione Enter para continuar...")


# Menú de coordinadores
def menu_de_coordinador(usuario_actual):
    while True:
        os.system('cls')
        titulo = f"MENÚ DE COORDINADORES - {usuario_actual}"
        print("\n" + "=" * 60)
        print(f"             {titulo}")
        print("=" * 60)
        print("1. Gestionar horas de voluntarios")
        print("2. Gestionar usuarios")
        print("3. Cerrar sesión")
        print("=" * 60)
        opc = input("\nElija una opción: ")  
        
        if opc == "1":
            gestionar_horas()
        elif opc == "2":
            gestionar_usuarios()
        elif opc == "3":
            print("Cerrando sesión... \n(Presione Enter para continuar...)")
            break
        else:
            print("Opción no válida")
            input("Presione Enter para continuar...")

# función iniciar sesión
def iniciar_sesión():
    titulo = "INICIAR SESIÓN"
    print("\n" + "=" * 60)
    print(f"                      {titulo}")
    print("=" * 60)
    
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

#función eliminar usuario (exclusiva para coordinadores)
def eliminar_usuario():
    titulo = "ELIMINAR USUARIO"
    print("\n" + "=" * 60)
    print(f"                    {titulo}")
    print("=" * 60)
    cusuario = input("Ingrese el nombre de usuario a eliminar: ").upper()
    datos = cargar_usuarios()
    
    for coord in datos["Coordinadores"]:
        if coord["usuario"] == cusuario:
            datos["Coordinadores"].remove(coord)
            
            guardar_usuario(Miembro(cusuario, "", "Coordinador", ""))
            print(f"Usuario {cusuario} eliminado correctamente")
            return
    
    for vol in datos["Voluntarios"]:
        if vol["usuario"] == cusuario:
            datos["Voluntarios"].remove(vol)
            
            guardar_usuario(Miembro(cusuario, "", "Voluntario", ""))
            print(f"Usuario {cusuario} eliminado correctamente")
            return
    
    print("Usuario no encontrado")

# Menú de voluntarios
def menu_de_voluntarios(usuario_actual):
    while True:
        os.system('cls')
        titulo = f"MENÚ DE VOLUNTARIOS - {usuario_actual}"
        print("\n" + "=" * 60)
        print(f"             {titulo}")
        print("=" * 60)
        print("1. Ingresar Horas")
        print("2. Ver mis horas aprobadas")
        print("3. Cerrar sesión")
        print("=" * 60)
        opc = input("\nElija una opción: ")  
        
        if opc == "1":
            os.system('cls')
            ingresar_horas(usuario_actual)
        elif opc == "2":
            os.system('cls')
            ver_mis_horas_aprobadas(usuario_actual)
        elif opc == "3":
            os.system('cls')
            print("Cerrando sesión...\n(Presione Enter para continuar...)")
            break
        else:
            print("Opción no válida")
        
        input("Presione Enter para continuar...")
        
# Menú principal
def menu_principal():
    while True:
        os.system('cls')
        crear_coordinador_por_defecto() 
        titulo = "MENÚ PRINCIPAL"
        print("\n" + "=" * 30)
        print(f"        {titulo}")
        print("=" * 30)
     
        print("1. Iniciar Sesión")  
        print("2. Salir")  
        print("=" * 30)
        opcion = input("\nElija una opción: ")

        if opcion == "1": 
            os.system('cls')
            iniciar_sesión()
    
        elif opcion == "2": 
            os.system('cls')
            print("¡Hasta pronto!")
            break
    
        else:
            os.system('cls')
            print("Opción no válida. Por favor, elija una opción entre 1 y 2.")
        
        input()
        
if __name__ == "__main__":
    menu_principal()