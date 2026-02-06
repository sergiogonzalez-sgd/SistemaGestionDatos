Sistema de Gestión de Usuarios y Productos (CLI) 

Descripción General 

Este proyecto consiste en una aplicación de consola (CLI) desarrollada en Python para la administración simulada de recursos corporativos. El sistema permite la gestión de inventario (productos) y personal (usuarios) mediante operaciones CRUD (Crear, Leer, Actualizar, Eliminar), implementando estrictos controles de seguridad lógica y jerarquía de permisos. 

El software ha sido diseñado bajo un paradigma modular, separando la lógica de negocio, la validación de datos y la interfaz de usuario en componentes independientes para garantizar la escalabilidad y mantenibilidad del código. 

Tecnologías Utilizadas y Justificación 

Para el desarrollo de esta solución se seleccionaron las siguientes tecnologías y librerías estándar: 

Lenguaje Python 3.x: 

Justificación: Se eligió por su sintaxis clara, su tipado dinámico fuerte y su amplia biblioteca estándar, lo que permite un desarrollo rápido enfocándose en la lógica de seguridad más que en la gestión de memoria de bajo nivel. 

Librería hashlib (Algoritmo SHA-256): 

Justificación: Fundamental para la ciberseguridad. Se utiliza para el hashing unidireccional de contraseñas. Esto asegura que las credenciales nunca se almacenen en texto plano, protegiendo la integridad del sistema incluso si la estructura de datos es comprometida. 

Librería os: 

Justificación: Permite la interacción con el sistema operativo anfitrión. Se utiliza específicamente para detectar el tipo de sistema (Windows NT o Unix/Linux) y ejecutar el comando de limpieza de pantalla adecuado (cls o clear), mejorando la experiencia de usuario. 

Estructuras de Datos en Memoria (Listas y Diccionarios): 

Decisión de Diseño: En esta versión del software, se optó por el almacenamiento volátil (RAM). Esta decisión prioriza la velocidad de ejecución y simplifica la arquitectura para fines académicos, permitiendo centrarse en la lógica de autenticación y validación de datos sin la sobrecarga de gestión de archivos o conexiones a bases de datos externas. 

Arquitectura del Proyecto 

El proyecto sigue una estructura modular para respetar el principio de separación de responsabilidades: 

main.py: Punto de entrada. Orquesta el ciclo de vida de la aplicación. 

modulos/usuarios.py: Gestiona la autenticación, roles y CRUD de usuarios. 

modulos/productos.py: Gestiona el inventario y validaciones de stock/precio. 

modulos/validaciones.py: Motor de reglas de negocio para la entrada de datos. 

modulos/funciones_utiles.py: Utilidades transversales de interfaz. 

Manual de Instalación y Ejecución 

Asegúrese de tener instalado Python 3. 

Clone o descargue este repositorio. 

Abra una terminal en la carpeta raíz del proyecto. 

Ejecute el comando: python main.py 

Credenciales de Acceso Predeterminadas 

Para acceder al sistema por primera vez, utilice la cuenta de Administrador hardcodeada en el sistema para fines de inicialización: 

Email: admin@correo.cl 

Contraseña: 1234 

Documentación Detallada de Funciones 

A continuación, se describen los módulos y las decisiones lógicas implementadas en cada función crítica. 

1. Módulo: main.py 

main(): Es la función principal. 

Decisión Lógica: Implementa un bloque try-except global para capturar interrupciones de teclado (KeyboardInterrupt) o errores críticos, asegurando que el programa finalice de manera controlada y no abrupta. 

Flujo: Llama primero a iniciar_sesion(). Solo si esta retorna True, permite el acceso a menu_principal(). 

2. Módulo: modulos/usuarios.py 

Este módulo maneja la seguridad y la gestión de personas. 

encriptar_pass(password): 

Recibe una cadena de texto y retorna su hash SHA-256 hexadecimal. Se utiliza tanto al registrar un usuario como al comparar contraseñas en el login. 

iniciar_sesion(): 

Gestiona el control de acceso. Permite un máximo de 3 intentos fallidos para prevenir ataques de fuerza bruta básicos. 

Decisión Lógica: Al validar las credenciales, actualiza el diccionario global usuario_actual mediante el método .update(). Esto permite que la sesión persista y sea accesible desde otros módulos (como productos) para validar permisos. 

registrar_usuario(): 

Solicita datos, valida formato de correo y encripta la contraseña antes de guardarla. 

Validación: Verifica que el correo no exista previamente en el conjunto email_registrado para evitar duplicados. 

eliminar_usuario(): 

Permite borrar un registro según su ID. 

Decisión de Seguridad: Incluye una cláusula de protección que impide que el usuario actualmente logueado se elimine a sí mismo, evitando inconsistencias en la sesión activa. 

3. Módulo: modulos/productos.py 

Gestiona el inventario de la empresa. 

registrar_producto(): 

Utiliza un contador global id_producto_global para asignar identificadores únicos incrementales. 

menu_productos(): 

Implementa el Control de Acceso Basado en Roles (RBAC). Utiliza la función tiene_permiso para decidir qué opciones mostrar en pantalla. Por ejemplo, un "Invitado" no verá la opción de "Eliminar producto". 

4. Módulo: modulos/validaciones.py 

Centraliza la sanitización de entradas para prevenir errores en tiempo de ejecución. 

validar_entero(mensaje): Asegura que la entrada sea numérica, evitando que el programa falle si el usuario ingresa letras en campos de ID o precio. 

validar_no_negativo(mensaje): Regla de negocio que impide precios o stock menores a cero. 

validar_correo(mensaje): Verifica que la cadena contenga "@" y ".", y realiza un split para asegurar estructura de usuario y dominio. 

confirmar(mensaje): Estandariza las preguntas de "Sí/No" para operaciones críticas, retornando un valor Booleano. 

5. Módulo: modulos/funciones_utiles.py 

limpiar_pantalla(): Detecta el sistema operativo (os.name) para ejecutar cls en Windows o clear en sistemas Unix, manteniendo la interfaz limpia tras cada transición de menú. 

tiene_permiso(usuario, accion): 

Lógica de Negocio: Define un diccionario de permisos donde las llaves son los roles ("Admin", "Trabajador", "Invitado") y los valores son listas de acciones permitidas. Esta función es el núcleo del sistema RBAC. 

Autoría 

Desarrollado por Sergio González Diaz en el contexto del Programa de educación Full Stack Python.