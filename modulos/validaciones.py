def validar_texto(mensaje): # esta funcion verifica que el texto no este vacio
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("Entrada no válida")

def validar_entero(mensaje): # esta funcion verifica que solo se ingresen numeros enteros
    while True:
        try:
            valor=int(input(mensaje))
            return valor
        except ValueError:
            print("Debe ingresar un número entero valido.")

def validar_no_negativo(mensaje): # esta funcion verifica que no se ingresen numeros negativos en el precio y stock
    while True:
        valor = validar_entero(mensaje)
        if valor >= 0:
            return valor
        print("El valor no puede ser negativo.")

def validar_nombre(mensaje): # esta funcion verifica que el nombre solo tenga letras y no este vacio
    while True:
        nombre=input(mensaje).strip()
        if not nombre:
            print("El nombre no puede estar vacio.")
            continue
        for n in nombre:
            if not (n.isalpha() or n == " "):
                print("El nombre solo puede contener letras.")
                break
        else:
            return nombre.title()

def validar_correo(mensaje): # esta funcion verifica que el correo tenga un formato valido de email
    while True:
        email=input(mensaje).strip().lower()
        if not email:
            print("El correo no puede estar vacio.")
            continue
        if "@" not in email or "." not in email:
            print("El correo debe contener '@' y '.' ")
            continue
        usuario,dominio=email.split("@",1)
        if not usuario or "." not in dominio:
            print("Formato de correo invalido , debe ser(ej: pedro@gmail.cl)")
            continue
        return email

def confirmar(mensaje): # esta funcion es para confirmar con un 'si' o 'no' los campos que desa actualizar
    while True:
        resp = input(f"{mensaje} (si/no): ").strip().lower()
        if resp == "si":
            return True
        elif resp == "no":
            return False
        else:
            print("Respuesta inválida. Solo se permite 'si' o 'no'.")