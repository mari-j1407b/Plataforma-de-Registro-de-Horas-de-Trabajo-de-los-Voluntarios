import json
import os
from typing import List, Dict, Any, Optional

RUTA_DATA = "data"
RUTA_USUARIOS = os.path.join(RUTA_DATA, "usuarios.json")
RUTA_HORAS = os.path.join(RUTA_DATA, "horas.json")

if not os.path.exists(RUTA_DATA):
    os.makedirs(RUTA_DATA)

# Estructuras de datos

class Miembro:
    """Estructura de datos para representar un miembro del sistema"""
    def __init__(self, usuario: str, contraseña: str, rol: str, nombre: str):
        self.usuario = usuario
        self.contraseña = contraseña
        self.rol = rol
        self.nombre = nombre

class Pila:
    """Implementación de una estructura de datos Pila (Stack)"""
    def __init__(self):
        self._elementos: List[Any] = []
    
    def apilar(self, elemento: Any) -> None:
        """Agrega un elemento a la pila"""
        self._elementos.append(elemento)
    
    def desapilar(self) -> Any:
        """Remueve y retorna el último elemento de la pila"""
        if self.esta_vacia():
            raise IndexError("La pila está vacía")
        return self._elementos.pop()
    
    def esta_vacia(self) -> bool:
        """Verifica si la pila está vacía"""
        return len(self._elementos) == 0
    
    def ver_tope(self) -> Any:
        """Retorna el último elemento sin removerlo"""
        if self.esta_vacia():
            return None
        return self._elementos[-1]
    
    def __len__(self) -> int:
        return len(self._elementos)

class Cola:
    """Implementación de una estructura de datos Cola (Queue)"""
    def __init__(self):
        self._elementos: List[Any] = []
    
    def encolar(self, elemento: Any) -> None:
        """Agrega un elemento a la cola"""
        self._elementos.append(elemento)
    
    def desencolar(self) -> Any:
        """Remueve y retorna el primer elemento de la cola"""
        if self.esta_vacia():
            raise IndexError("La cola está vacía")
        return self._elementos.pop(0)
    
    def esta_vacia(self) -> bool:
        """Verifica si la cola está vacía"""
        return len(self._elementos) == 0
    
    def ver_frente(self) -> Any:
        """Retorna el primer elemento sin removerlo"""
        if self.esta_vacia():
            return None
        return self._elementos[0]
    
    def __len__(self) -> int:
        return len(self._elementos)

# Métodos de ordenamiento

def bubble_sort_usuarios(usuarios: List[Dict], clave: str = "usuario") -> List[Dict]:
    """Ordenamiento Bubble Sort para listas de usuarios"""
    n = len(usuarios)
    for i in range(n):
        for j in range(0, n - i - 1):
            if usuarios[j][clave] > usuarios[j + 1][clave]:
                usuarios[j], usuarios[j + 1] = usuarios[j + 1], usuarios[j]
    return usuarios

def quick_sort_usuarios(usuarios: List[Dict], clave: str = "usuario") -> List[Dict]:
    """Ordenamiento Quick Sort recursivo para listas de usuarios"""
    if len(usuarios) <= 1:
        return usuarios
    
    pivot = usuarios[len(usuarios) // 2]
    left = [x for x in usuarios if x[clave] < pivot[clave]]
    middle = [x for x in usuarios if x[clave] == pivot[clave]]
    right = [x for x in usuarios if x[clave] > pivot[clave]]
    
    return quick_sort_usuarios(left, clave) + middle + quick_sort_usuarios(right, clave)

def insertion_sort_horas(registros: List[Dict], clave: str = "horas") -> List[Dict]:
    """Ordenamiento Insertion Sort para registros de horas"""
    for i in range(1, len(registros)):
        key = registros[i]
        j = i - 1
        while j >= 0 and registros[j][clave] < key[clave]:  # Orden descendente
            registros[j + 1] = registros[j]
            j -= 1
        registros[j + 1] = key
    return registros

# Métodos de búsqueda

def busqueda_lineal_usuarios(usuarios: List[Dict], usuario_buscar: str) -> Optional[Dict]:
    """
    Búsqueda lineal/secuencial en lista de usuarios
    Similar al ejemplo de búsqueda de productos
    """
    usuario_buscar = usuario_buscar.lower()
    for usuario in usuarios:
        if usuario["usuario"].lower() == usuario_buscar:
            return usuario
    return None

def busqueda_binaria_usuarios(usuarios: List[Dict], usuario_buscar: str) -> Optional[Dict]:
    """
    Búsqueda binaria en lista ordenada de usuarios
    Similar al ejemplo de búsqueda de clientes
    """
    # Primero ordenamos la lista alfabéticamente por usuario
    usuarios_ordenados = sorted(usuarios, key=lambda x: x["usuario"])
    
    inicio = 0
    fin = len(usuarios_ordenados) - 1
    usuario_buscar = usuario_buscar.lower()
    
    while inicio <= fin:
        medio = (inicio + fin) // 2
        usuario_medio = usuarios_ordenados[medio]["usuario"].lower()
        
        if usuario_medio == usuario_buscar:
            return usuarios_ordenados[medio]
        elif usuario_medio < usuario_buscar:
            inicio = medio + 1
        else:
            fin = medio - 1
    
    return None

class TablaHashUsuarios:
    """Implementación de tabla hash para búsqueda eficiente de usuarios"""
    def __init__(self, tamaño: int = 100):
        self.tamaño = tamaño
        self.tabla: List[List[Dict]] = [[] for _ in range(tamaño)]
    
    def _funcion_hash(self, clave: str) -> int:
        """Función hash para convertir usuario a índice"""
        return sum(ord(c) for c in clave) % self.tamaño
    
    def insertar(self, usuario: Dict) -> None:
        """Inserta un usuario en la tabla hash"""
        indice = self._funcion_hash(usuario["usuario"])
        self.tabla[indice].append(usuario)
    
    def buscar(self, usuario: str) -> Optional[Dict]:
        """Busca un usuario en la tabla hash usando búsqueda lineal dentro del bucket"""
        indice = self._funcion_hash(usuario)
        usuario = usuario.lower()
        
        for user in self.tabla[indice]:
            if user["usuario"].lower() == usuario:
                return user
        return None
    
    def cargar_desde_lista(self, usuarios: List[Dict]) -> None:
        """Carga una lista de usuarios en la tabla hash"""
        for usuario in usuarios:
            self.insertar(usuario)

# Uso de otros métodos 

def calcular_total_horas_recursivo(registros: List[Dict], index: int = 0) -> float:
    """Función recursiva para calcular total de horas"""
    if index >= len(registros):
        return 0
    return registros[index]["horas"] + calcular_total_horas_recursivo(registros, index + 1)

def buscar_usuario_recursivo(usuarios: List[Dict], usuario_buscar: str, index: int = 0) -> Optional[Dict]:
    """Búsqueda recursiva de usuario similar a búsqueda lineal"""
    if index >= len(usuarios):
        return None
    
    usuario_buscar = usuario_buscar.lower()
    if usuarios[index]["usuario"].lower() == usuario_buscar:
        return usuarios[index]
    
    return buscar_usuario_recursivo(usuarios, usuario_buscar, index + 1)

def procesar_registros_con_pila(registros: List[Dict]) -> List[Dict]:
    """Procesa registros usando estructura Pila"""
    pila = Pila()
    
    # Apilar todos los registros
    for registro in registros:
        pila.apilar(registro)
    
    # Procesar en orden LIFO (Last In First Out)
    resultados = []
    while not pila.esta_vacia():
        registro = pila.desapilar()
        resultados.append(registro)
    
    return resultados

def procesar_solicitudes_con_cola(solicitudes: List[Dict]) -> List[Dict]:
    """Procesa solicitudes usando estructura Cola"""
    cola = Cola()
    
    # Encolar todas las solicitudes
    for solicitud in solicitudes:
        cola.encolar(solicitud)
    
    # Procesar en orden FIFO (First In First Out)
    resultados = []
    while not cola.esta_vacia():
        solicitud = cola.desencolar()
        resultados.append(solicitud)
    
    return resultados

#  Funciones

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
    print(f"                   {titulo}")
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
    
    # Usar búsqueda lineal mejorada para verificar existencia
    todos_usuarios = datos.get("Coordinadores", []) + datos.get("Voluntarios", [])
    usuario_existente = busqueda_lineal_usuarios(todos_usuarios, miembro.usuario)
    
    if usuario_existente:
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
    
    # Usar ordenamiento para mostrar las horas
    mis_horas_ordenadas = insertion_sort_horas(mis_horas.copy())
    
    total_horas = calcular_total_horas_recursivo(mis_horas_ordenadas)
    for i, registro in enumerate(mis_horas_ordenadas, 1):
        print(f"   Descripcion: {registro['descripcion']}")
        print(f"{i}. Horas: {registro['horas']}")
    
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
    
    # Usar ordenamiento para mostrar voluntarios alfabéticamente
    voluntarios_ordenados = bubble_sort_usuarios(voluntarios.copy())
    
    for i, voluntario in enumerate(voluntarios_ordenados, 1):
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
    
    # Uso de la  estructura de pila para procesar solicitudes
    solicitudes_pendientes = procesar_registros_con_pila(horas_data["pendientes"].copy())
    
    for i, registro in enumerate(solicitudes_pendientes, 1):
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

def iniciar_sesión():
    titulo = "INICIAR SESIÓN"
    print("\n" + "=" * 60)
    print(f"                      {titulo}")
    print("=" * 60)
    
    cusuario = input("Ingrese su nombre de usuario: ").upper()
    ccontraseña = input("Ingrese su Contraseña: ")
    datos = cargar_usuarios()
    
    # Usar tabla hash para búsqueda más eficiente
    tabla_hash = TablaHashUsuarios()
    tabla_hash.cargar_desde_lista(datos["Coordinadores"] + datos["Voluntarios"])
    
    usuario_encontrado = tabla_hash.buscar(cusuario)
    
    if usuario_encontrado and usuario_encontrado["contraseña"] == ccontraseña:
        rol = "coordinador" if cusuario.startswith("COORD.") else "voluntario"
        print(f"Iniciaste sesion como {rol} {cusuario}")
        input("Presione Enter para continuar...")
        
        if rol == "coordinador":
            menu_de_coordinador(cusuario)
        else:
            menu_de_voluntarios(cusuario)
        return {"usuario": cusuario, "rol": rol}
        
    print("Usuario o contraseña incorrectos")
    input("Presione Enter para continuar...")
    return None

def eliminar_usuario():
    titulo = "ELIMINAR USUARIO"
    print("\n" + "=" * 60)
    print(f"                   {titulo}")
    print("=" * 60)
    cusuario = input("Ingrese el nombre de usuario a eliminar: ").upper()
    datos = cargar_usuarios()
    
    # Usao de búsqueda lineal para encontrar usuario (Voluntarios o Coordinadores)
    todos_usuarios = datos.get("Coordinadores", []) + datos.get("Voluntarios", [])
    usuario_encontrado = busqueda_lineal_usuarios(todos_usuarios, cusuario)
    
    if usuario_encontrado:
        if usuario_encontrado in datos["Coordinadores"]:
            datos["Coordinadores"].remove(usuario_encontrado)
        else:
            datos["Voluntarios"].remove(usuario_encontrado)
        
        with open(RUTA_USUARIOS, "w", encoding='utf-8') as archivo:
            json.dump(datos, archivo, indent=4, ensure_ascii=False)
        print(f"Usuario {cusuario} eliminado correctamente")
    else:
        print("Usuario no encontrado")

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
     
 # MENU PRINCIPALL       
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