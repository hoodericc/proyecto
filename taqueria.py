"""
Proyecto Taqueria
Sistema de pedidos para una taqueria.
El programa tiene un menu principal para ver los productos o hacer un pedido.
Al hacer un pedido pide el nombre del cliente, permite agregar varios
productos, valida lo que el usuario captura y al final muestra un resumen de
la compra con el nombre del cliente y el total a pagar.
"""

# constantes del menu (matriz: cada renglon es un producto)
COL_NOMBRE = 0
COL_PRECIO = 1
COL_CATEGORIA = 2

MENU = [
    ["Taco de pastor", 15, "Tacos"],
    ["Taco de bistec", 18, "Tacos"],
    ["Taco de suadero", 16, "Tacos"],
    ["Gringa", 35, "Especiales"],
    ["Quesadilla", 20, "Especiales"],
    ["Refresco", 20, "Bebidas"],
    ["Agua fresca", 25, "Bebidas"],
]

# constantes del pedido (matriz: cada renglon es un producto pedido)
PED_NOMBRE = 0
PED_CANTIDAD = 1
PED_SUBTOTAL = 2

# constantes de formato para alinear el texto en pantalla
ANCHO_TEXTO = 22
ANCHO_PRECIO = 6

"""
================== funciones de validacion  ==================================
"""


def valida_opcion(opcion, total_productos):
    """
    (uso de funciones, condicionales)
    recibe: opcion cadena de texto, total_productos entero
    revisa que la opcion sea un numero entre 1 y total_productos
    devuelve: True si la opcion es valida, False si no lo es
    """
    if opcion.isdigit():
        numero = int(opcion)
        if numero >= 1 and numero <= total_productos:
            return True
    return False


def valida_cantidad(cantidad):
    """
    (uso de funciones, condicionales)
    recibe: cantidad cadena de texto
    revisa que la cantidad sea un numero entero mayor a 0
    devuelve: True si la cantidad es valida, False si no lo es
    """
    if cantidad.isdigit():
        if int(cantidad) > 0:
            return True
    return False


def valida_nombre(nombre):
    """
    (manejo de cadenas, uso de funciones)
    recibe: nombre cadena de texto
    revisa que el nombre no este vacio y que solo tenga letras y espacios
    devuelve: True si el nombre es valido, False si no lo es
    """
    sin_espacios = nombre.replace(" ", "")
    return sin_espacios.isalpha()


"""
================== funciones de cadenas  =====================================
"""


def limpia_nombre(nombre):
    """
    (manejo de cadenas, uso de funciones)
    recibe: nombre cadena de texto
    quita los espacios sobrantes y pone la primera letra de cada palabra en
    mayuscula. Ejemplo: "  juan   perez " -> "Juan Perez"
    devuelve: nombre limpio cadena de texto
    """
    return " ".join(nombre.split()).title()


def formatea_linea(texto, valor):
    """
    (manejo de cadenas, uso de funciones)
    recibe: texto cadena de texto, valor numerico
    alinea el texto a la izquierda y el precio a la derecha para que las
    columnas se vean ordenadas
    devuelve: linea cadena de texto
    """
    precio = "$" + str(valor)
    return texto.ljust(ANCHO_TEXTO) + precio.rjust(ANCHO_PRECIO)


"""
================== funciones de calculo  =====================================
"""


def calcula_subtotal(precio, cantidad):
    """
    (uso de operadores, uso de funciones)
    recibe: precio valor numerico, cantidad valor numerico
    multiplica el precio de un producto por la cantidad pedida
    devuelve: subtotal numerico
    """
    return precio * cantidad


"""
================== funciones de pantalla  ====================================
"""


def muestra_menu_principal():
    """
    (manejo de cadenas, uso de funciones)
    imprime en pantalla el menu principal del programa
    """
    print("\n" + " TAQUERIA ".center(30, "="))
    print("1. Ver menu de productos")
    print("2. Hacer un pedido")
    print("3. Salir")


def muestra_menu(menu):
    """
    (matrices, manejo de cadenas, ciclos)
    recibe: menu matriz donde cada renglon es [nombre, precio, categoria]
    imprime en pantalla cada producto con su numero, precio y categoria
    """
    print("\n----- Menu de productos -----")
    for i in range(len(menu)):
        numero = str(i + 1) + ". "
        linea = formatea_linea(menu[i][COL_NOMBRE], menu[i][COL_PRECIO])
        print(numero + linea + "  " + menu[i][COL_CATEGORIA])


def muestra_resumen(nombre, pedido, total):
    """
    (matrices, manejo de cadenas, ciclos)
    recibe: nombre cadena de texto, pedido matriz donde cada renglon es
            [nombre, cantidad, subtotal], total valor numerico
    imprime en pantalla el cliente, cada producto del pedido y el total a
    pagar
    """
    print("\n----- Resumen de tu pedido -----")
    print("Cliente:", nombre)
    for renglon in pedido:
        texto = str(renglon[PED_CANTIDAD]) + " x " + renglon[PED_NOMBRE]
        print(formatea_linea(texto, renglon[PED_SUBTOTAL]))
    print("-" * (ANCHO_TEXTO + ANCHO_PRECIO))
    print(formatea_linea("TOTAL", total))


"""
================== funciones de integracion  =================================
"""


def pide_nombre():
    """
    (manejo de cadenas, ciclos, uso de funciones)
    pide el nombre del cliente hasta que capture uno valido
    devuelve: nombre limpio cadena de texto
    """
    nombre = input("\nNombre del cliente: ")
    while not valida_nombre(nombre):
        print("Nombre invalido, usa solo letras")
        nombre = input("Nombre del cliente: ")
    return limpia_nombre(nombre)


def toma_pedido(menu):
    """
    (matrices, uso de funciones, condicionales, ciclos)
    recibe: menu matriz donde cada renglon es [nombre, precio, categoria]
    funcion de integracion, repite el menu hasta que el usuario ya no quiera
    agregar productos. Valida cada opcion y cantidad capturada y acumula el
    total del pedido.
    devuelve: pedido matriz donde cada renglon es [nombre, cantidad,
              subtotal], total valor numerico
    """
    pedido = []
    total = 0
    seguir = "s"

    while seguir == "s":
        muestra_menu(menu)
        opcion = input("\nElige el numero del producto: ")

        if valida_opcion(opcion, len(menu)):
            cantidad = input("Cantidad: ")

            if valida_cantidad(cantidad):
                producto = menu[int(opcion) - 1]
                subtotal = calcula_subtotal(producto[COL_PRECIO],
                                            int(cantidad))
                total = total + subtotal
                pedido.append([producto[COL_NOMBRE], int(cantidad), subtotal])
                print("Agregado:", cantidad, "x", producto[COL_NOMBRE])
            else:
                print("Cantidad invalida, debe ser un numero mayor a 0")
        else:
            print("Opcion invalida, elige un numero del menu")

        seguir = input("\n¿Deseas agregar otro producto? s/n ").strip().lower()

    return pedido, total


"""
========  parte principal del programa =======================================
"""

opcion_principal = ""

while opcion_principal != "3":
    muestra_menu_principal()
    opcion_principal = input("Elige una opcion: ").strip()

    if opcion_principal == "1":
        muestra_menu(MENU)
    elif opcion_principal == "2":
        nombre_cliente = pide_nombre()
        pedido_final, total_final = toma_pedido(MENU)
        if len(pedido_final) > 0:
            muestra_resumen(nombre_cliente, pedido_final, total_final)
        else:
            print("\nNo agregaste ningun producto")
    elif opcion_principal == "3":
        print("\n¡Gracias por visitarnos! Buen provecho")
    else:
        print("Opcion invalida, elige 1, 2 o 3")
