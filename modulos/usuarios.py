import hashlib 
from modulos.validaciones import validar_texto, validar_entero, validar_nombre, validar_correo, confirmar
from modulos.funciones_utiles import limpiar_pantalla, pausar, reordenar_ids, tiene_permiso

def encriptar_pass(password): # esta funcion es para encriptar contraseñas
    return hashlib.sha256(password.encode()).hexdigest()

usuario_actual = {}

usuarios = [  # cree este usuario estandar para iniciar sesion
    {
        "id": 1,
        "nombre": "Administrador",
        "email": "admin@correo.cl",
        "password": encriptar_pass("1234"),
        "rol": "Admin"
    }
]

email_registrado = {"admin@correo.cl"}
ROLES = ("Admin", "Trabajador", "Invitado")


def iniciar_sesion(): # esta funcion es para iniciar sesion con solo tres intentos
    intentos = 3 
    while intentos > 0:
        limpiar_pantalla()
        print(f"---- INICIO DE SESIÓN (Intentos restantes: {intentos}) ----")
        email = input("Email: ").strip().lower()
        password = input("Contraseña: ").strip()
        
        # Encriptamos la contraseña ingresada para compararla con la guardada
        pass_hash = encriptar_pass(password)
        
        for u in usuarios:
            if u["email"] == email and u["password"] == pass_hash:
                usuario_actual.clear()
                usuario_actual.update(u)
                
                print(f"\n¡Bienvenido {u['nombre']}!")
                pausar()
                return True
        
        print("\nError: Correo o contraseña incorrectos.")
        intentos -= 1
        pausar()
        
    print("\nHa excedido el número de intentos.")
    return False

def menu_usuarios(): # este es el menu principal de usuarios y separa las funciones dependiendo el rol del usuario
    while True:
        try:
            limpiar_pantalla()
            print(f"---- MENÚ USUARIOS (Usuario: {usuario_actual.get('nombre', 'Desconocido')}) ----")
            print("1. Listar usuarios")

            if tiene_permiso(usuario_actual, "crear"):
                print("2. Registrar usuario")
            if tiene_permiso(usuario_actual, "actualizar"):
                print("3. Actualizar usuario")
            if tiene_permiso(usuario_actual, "eliminar"):
                print("4. Eliminar usuario")
            print("5. Buscar usuario")
            print("6. Volver")

            opcion = input("Ingrese una opcion:").strip()
            if opcion == "1":
                listar_usuarios()
            elif opcion == "2" and tiene_permiso(usuario_actual, "crear"):
                registrar_usuario()
            elif opcion == "3" and tiene_permiso(usuario_actual, "actualizar"):
                actualizar_usuario()
            elif opcion == "4" and tiene_permiso(usuario_actual, "eliminar"):
                eliminar_usuario()
            elif opcion == "5":
                buscar_usuario()
            elif opcion == "6":
                print("Volviendo al Menu Principal.")
                break
            else:
                print("Opcion invalida o sin permisos")
                pausar()
        except Exception as e:
            print(f"Error inesperado: {e}")
            pausar()

def registrar_usuario(): # esta funcion permite registrar nuevos usuarios y seleccionar el tipo de rol
    try:
        limpiar_pantalla()
        print("---- REGISTRAR NUEVO USUARIO ----")
        nombre = validar_nombre("Nombre: ") # se ingresa el nombre y el email
        email = validar_correo("Email: ")
        
        if email in email_registrado: # se verifica que el email no este registrado
            print("El correo ya esta registrado")
            pausar()
            return
        password = validar_texto("Contraseña temporal: ") # se crea una contraseña
        
        print("\nSeleccione rol:") # se elige el rol para el usuario 
        for i, rol in enumerate(ROLES, start=1):
            print(f"{i}. {rol}")
        
        opcion = validar_entero("Elige una opcion:")

        if opcion < 1 or opcion > len(ROLES):
            print("Rol invalido")
            return

        usuario = {
            "id": len(usuarios) + 1,
            "nombre": nombre,
            "email": email,
            "password": encriptar_pass(password), 
            "rol": ROLES[opcion - 1]
        }
        usuarios.append(usuario) # se agrega el usuario registrado al sistema
        email_registrado.add(email)
        print(f"Usuario registrado correctamente | ID {usuario['id']}")
        pausar()
    except Exception as e:
        print(f"Error al registrar usuario: {e}")
        pausar()

def listar_usuarios(): # esta funcion muestra los usuarios registrados
    try:
        limpiar_pantalla()
        if not usuarios:
            print("No hay usuarios registrados")
            pausar()
            return
        
        print("---- LISTA DE USUARIOS ----")
        for u in usuarios:
            print(
                f"ID: {u['id']} | "
                f"Nombre: {u['nombre']} | "
                f"Email: {u['email']} | "
                f"Rol: {u['rol']}"
            )
        pausar()
    except Exception as e:
        print(f"Error al listar usuarios: {e}")
        pausar()

def buscar_usuario(): # esta funcion permite buscar usuarios seleccionando el ID
    try:
        limpiar_pantalla()
        listar_usuarios() # se muestra los usuarios registrados
        if not usuarios:
            return
            
        print("-" * 30)
        id_usuario = validar_entero("Ingrese el ID del usuario que desea buscar: ") # se ingresa el ID que desea buscar
        for u in usuarios:
            if u["id"] == id_usuario:
                print(
                    f"\n[Usuario Encontrado]\n" # se muestra el usuario buscado
                    f"ID: {u['id']} | "
                    f"Nombre: {u['nombre']} | "
                    f"Email: {u['email']} | "
                    f"Rol: {u['rol']}"
                )
                pausar()
                return
        print("Usuario no encontrado")
        pausar()
    except Exception as e:
        print(f"Error al buscar usuario: {e}")
        pausar()

def actualizar_usuario(): # esta funcion permite actualizar usuarios existentes
    try:
        limpiar_pantalla()
        print("---- ACTUALIZAR USUARIO ----")
        listar_usuarios() # se muestran los usuarios registrados
        if not usuarios:
            return

        print("-" * 30)
        id_usuario = validar_entero("Ingrese ID del usuario que desea actualizar: ") # aca se elije el ID del usuario que se quiere actualizar
        
        for u in usuarios:
            if u["id"] == id_usuario:
                print(f"\nEditando a: {u['nombre']}")

                if confirmar("¿Desea cambiar el nombre?"): # se confirma si quiere cambiar el nombre
                    u["nombre"] = validar_nombre("Ingrese nuevo nombre: ") # se ingresa el nuevo nombre
                
                if confirmar("¿Desea cambiar el email?"): # se confirma si quiere cambiar el email
                    nuevo_email = validar_correo("Ingrese nuevo email: ") # se escribe un nuevo email
                    if nuevo_email != u["email"] and nuevo_email in email_registrado:
                        print("Error: El correo ya esta en uso por otro usuario.")
                    else:
                        email_registrado.discard(u["email"])
                        email_registrado.add(nuevo_email)
                        u["email"] = nuevo_email

                if confirmar("¿Desea cambiar la contraseña?"): # se confirma si quiere cambiar la contraseña
                    nueva_pass = validar_texto("Ingrese nueva contraseña: ") # se ingresa la nueva contraseña
                    u["password"] = encriptar_pass(nueva_pass)

                if confirmar("¿Desea cambiar el rol?"): # se confirma si quiere cambiar el rol
                    print("\nSeleccione nuevo rol:") 
                    for i, rol in enumerate(ROLES, start=1):
                        print(f"{i}. {rol}")
                
                    opcion = validar_entero("Elige una opcion:") # se elige el nuevo rol
                    if 1 <= opcion <= len(ROLES):
                        u["rol"] = ROLES[opcion - 1]
                    else:
                        print("Rol inválido, se mantiene el anterior")

                print("Usuario actualizado correctamente")
                pausar()
                return
        print("Usuario no encontrado")
        pausar()
    except Exception as e:
        print(f"Error al actualizar usuario: {e}")
        pausar()

def eliminar_usuario(): # esta funcion permite eliminar usuarios 
    try:
        limpiar_pantalla()
        if not tiene_permiso(usuario_actual, "eliminar"): # dependiendo el rol que tenga el usuario permite eliminar 
            print("No tiene permisos para eliminar usuarios")
            pausar()
            return
            
        print("---- ELIMINAR USUARIO ----")
        listar_usuarios() # se muestran los usuarios que existen 
        if not usuarios:
            return
        
        print("-" * 30)
        id_usuario = validar_entero("Ingrese ID del usuario a eliminar: ") # aca se elije el ID del usuario que se quiere eliminar
        
        for u in usuarios:
            if u["id"] == id_usuario:
                if u["id"] == usuario_actual["id"]:
                    print("Error: No puedes eliminar tu propio usuario mientras estás conectado.")
                    pausar()
                    return

                if confirmar(f"¿Seguro que desea eliminar a {u['nombre']}?"): # aca el programa te pregunta si estas seguro de eliminar el usuario seleccionado
                    usuarios.remove(u)
                    email_registrado.discard(u["email"])
                    reordenar_ids(usuarios)
                    print(f"Usuario con ID {id_usuario} eliminado correctamente")
                else:
                    print("Eliminacion cancelada")
                pausar()
                return
        print("Usuario no encontrado")
        pausar()
    except Exception as e:
        print(f"Error al eliminar usuario: {e}")
        pausar()