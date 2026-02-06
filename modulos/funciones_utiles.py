import os

def limpiar_pantalla(): # esta funcion limpia la pantalla de la consola
    try:
        os.system('cls' if os.name == 'nt' else 'clear')
    except Exception:
        print("No se pudo limpiar la pantalla.")

def pausar(): # esta funcion pausa la ejecucion del programa hasta que el usuario presione la tecla ENTER
    try:
        input("\nPresione ENTER para continuar...")
    except Exception:
        pass

def reordenar_ids(lista): # esta funcion reordena los IDs 
    for index,item in enumerate(lista,start=1):
        item["id"]=index

def tiene_permiso(usuario_actual,accion): # esta funcion verifica los permisos segun el rol de usuario
    permisos={
        "Admin":["ver","crear","actualizar","eliminar"],
        "Trabajador":["ver","crear","actualizar"],
        "Invitado":["ver"]
    }
    return accion in permisos.get(usuario_actual["rol"],[])