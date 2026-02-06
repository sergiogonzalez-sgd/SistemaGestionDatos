from modulos.validaciones import validar_texto,validar_nombre, validar_entero, validar_no_negativo, confirmar
from modulos.funciones_utiles import limpiar_pantalla,pausar,tiene_permiso
from modulos.usuarios import usuario_actual

productos = []
id_producto_global = 1

def mostrar_productos(): # esta funcion muestra los productos
    if not productos:
        print("No hay productos registrados.")
        return False
    
    print("\n---- PRODUCTOS DISPONIBLES ----")
    for p in productos:
        print(
            f"ID: {p['id']} | "
            f"Nombre: {p['nombre']} | "
            f"Precio: ${p['precio']} | "
            f"Stock: {p['stock']}"
        )
    return True

def menu_productos(): # este es el menu principal de los productos para escoger entre las diferentes opciones
    while True:
        try:
            limpiar_pantalla()
            print("\n---- MENÚ PRODUCTOS ----")
            print("1. Listar productos")
            print("2. Buscar producto")

            if tiene_permiso(usuario_actual,"crear"):
                print("3. Registrar producto")
            
            if tiene_permiso(usuario_actual,"actualizar"):
                print("4. Actualizar producto")

            if tiene_permiso(usuario_actual,"eliminar"):
                print("5. Eliminar producto")
            
            print("6. Volver")

            opcion = input("Ingrese una opción: ").strip()

            if opcion == "1":
                listar_productos()
            elif opcion == "2":
                buscar_producto()
            elif opcion == "3" and tiene_permiso(usuario_actual,"crear"):
                registrar_producto()
            elif opcion == "4" and tiene_permiso(usuario_actual,"actualizar"):
                actualizar_producto()
            elif opcion == "5" and tiene_permiso(usuario_actual,"eliminar"):
                eliminar_producto()
            elif opcion == "6":
                print("Volviendo al menú principal...")
                break
            else:
                print("Opción inválida.")
                pausar()
        except Exception as e:
            print(f"Error inesperado: {e}")
            pausar()

def registrar_producto(): # esta funcion te permite agregar productos nuevos
    global id_producto_global
    try:
        limpiar_pantalla()
        nombre = validar_texto("Nombre producto: ") # se ingresa el nombre,precio y stock del producto
        precio = validar_no_negativo("Precio: ")
        stock = validar_no_negativo("Stock: ")
        producto = {
            "id": id_producto_global,
            "nombre": nombre,
            "precio": precio,
            "stock": stock
        }
        productos.append(producto) # se agrega el nuevo producto al sistema
        print(f"Producto '{nombre}' registrado con ID {id_producto_global}")
        pausar()
        id_producto_global += 1
    except Exception as e:
        print(f"Error al registrar producto: {e}")
        pausar()


def listar_productos(): # esta funcion te muestra los productos
    try:
        limpiar_pantalla()
        if not mostrar_productos():
            pausar()
            return
        pausar()
    except Exception as e:
        print(f"Error al listar productos: {e}")
        pausar()

def buscar_producto(): # esta funcion permite buscar productos seleccionando el ID
    try:
        limpiar_pantalla()
        if not mostrar_productos():
            pausar()
            return

        id_producto = validar_entero("\nIngrese el ID del producto que desea buscar: ") # se ingresa el ID para buscar productos
        for p in productos:
            if p["id"] == id_producto:
                print("\nProducto encontrado:")
                print(
                    f"ID: {p['id']} | "
                    f"Nombre: {p['nombre']} | "
                    f"Precio: ${p['precio']} | "
                    f"Stock: {p['stock']}"
                )
                pausar()
                return
        print("Producto no encontrado.")
        pausar()
    except Exception as e:
        print(f"Error al buscar producto: {e}")
        pausar()

def actualizar_producto(): # esta funcion permite actualizar un producto seleccionando el ID
    try:
        limpiar_pantalla()
        if not mostrar_productos(): # muestra los productos registrados
            pausar()
            return

        id_producto = validar_entero("\nIngrese ID del producto que desea actualizar: ") # se ingresa el ID del producto
        for p in productos:
            if p["id"] == id_producto:
                print(f"\nProducto actual: {p['nombre']}")
                if confirmar("¿Desea cambiar el nombre?"): # pide confirmacion para cambiar el nombre
                    p["nombre"] = validar_nombre("Nuevo nombre: ") # se ingresa el nuevo nombre

                if confirmar("¿Desea cambiar el precio?"): # pide confirmacion para cambiar el precio
                    p["precio"] = validar_no_negativo("Nuevo precio: ") # se ingresa el nuevo precio

                if confirmar("¿Desea cambiar el stock?"): # pide confirmacion para cambiar el stock
                    p["stock"] = validar_no_negativo("Nuevo stock: ") # se ingresa el nuevo stock

                print("\nProducto actualizado correctamente:")
                pausar()
                return
        print("No existe un producto con ese ID.")
        pausar()
    except Exception as e:
        print(f"Error al actualizar producto: {e}")
        pausar()


def eliminar_producto(): # esta funcion permite eliminar un producto seleccionando el ID
    try:
        limpiar_pantalla()
        if not mostrar_productos():
            pausar()
            return
        id_producto = validar_entero("\nIngrese ID del producto que desea eliminar: ") # se ingresa el ID del producto para eliminar
        for p in productos:
            if p["id"] == id_producto:
                if confirmar("¿Está seguro de eliminar este producto?"): # se confirma antes de eliminar un producto
                    productos.remove(p)
                    print("Producto eliminado correctamente.")
                else:
                    print("Eliminación cancelada.")
                pausar()
                return
        print("Producto no encontrado.")
        pausar()
    except Exception as e:
        print(f"Error al eliminar producto: {e}")
        pausar()