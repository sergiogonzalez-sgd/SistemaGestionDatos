from modulos.usuarios import menu_usuarios
from modulos.productos import menu_productos
from modulos.funciones_utiles import limpiar_pantalla,pausar

def menu_principal(): # este es el menu principal del sistema , permite acceder a modulos de usuarios y productos
    while True:
        try:
            limpiar_pantalla()
            print("-" * 35)
            print("          MENÚ PRINCIPAL    ")
            print("-" * 35)
            print("1. Gestion de usuarios")
            print("2. Gestion de productos")
            print("3. Salir")

            opcion=input("Seleccione una opcion:").strip()

            if opcion=="1":
                menu_usuarios()
            elif opcion=="2":
                menu_productos()
            elif opcion=="3":
                print("Saliendo del Sistema")
                break
            else:
                print("Opcion invalida")
            
            pausar()
        except Exception as e:
            print(f"Error en el menú principal: {e}")
            pausar()