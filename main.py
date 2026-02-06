from modulos.menu import menu_principal
from modulos.usuarios import iniciar_sesion

def main(): # esta es la funcion principal del sistema donde se inicia la ejecucion del programa
    try:
        if iniciar_sesion(): # se debe iniciar sesion para ingresar al programa
            menu_principal()
        else:
            print("\nSaliendo del sistema...")
            
    except KeyboardInterrupt:
        print("\nPrograma finalizado por el usuario")
    except Exception as e:
        print(f"Error crítico en el sistema: {e}")
    
if __name__ == "__main__":
    main()