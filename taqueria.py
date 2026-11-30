"""
Proyecto Taqueria
Sistema de pedidos para una taqueria.
El programa carga los productos desde el archivo menu.txt y muestra un menu
principal para ver el menu completo o por categoria, hacer pedidos, recibir
una recomendacion al azar, consultar el historial de pedidos y ver las ventas
totales. Cada pedido se guarda en el archivo pedidos.txt con su fecha y hora,
y las compras grandes reciben un descuento.
"""

# bibliotecas
import os
import random
from datetime import datetime

# rutas de los archivos (estan en la misma carpeta que este programa)
CARPETA = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_MENU = os.path.join(CARPETA, "menu.txt")
ARCHIVO_PEDIDOS = os.path.join(CARPETA, "pedidos.txt")

# columnas de la matriz del menu (cada renglon es un producto)
COL_NOMBRE = 0
COL_PRECIO = 1
COL_CATEGORIA = 2

# columnas de la matriz del pedido (cada renglon es un producto pedido)
PED_NOMBRE = 0
PED_CANTIDAD = 1
PED_SUBTOTAL = 2

# columnas de la matriz del historial (cada renglon es un pedido guardado)
HIS_FECHA = 0
HIS_NOMBRE = 1
HIS_DETALLE = 2
HIS_TOTAL = 3

# formato de pantalla
ANCHO_TEXTO = 22
ANCHO_PRECIO = 6
ANCHO_NOMBRE = 20

# descuento: porcentaje que se descuenta cuando la compra llega al minimo
DESCUENTO_MINIMO = 150
PORCENTAJE_DESCUENTO = 10

# opcion del menu principal que termina el programa
OPCION_SALIR = "7"

"""
================== funciones de validacion  ==================================
"""


def valida_opcion(opcion, total_opciones):
    """
    (uso de funciones, condicionales)
    recibe: opcion cadena de texto, total_opciones entero
    revisa que la opcion sea un numero entre 1 y total_opciones
    devuelve: True si la opcion es valida, False si no lo es
    """
    if opcion.isdigit():
        numero = int(opcion)
        if numero >= 1 and numero <= total_opciones:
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


def calcula_descuento(subtotal):
    """
    (uso de operadores, condicionales, uso de funciones)
    recibe: subtotal valor numerico
    si el subtotal llega a DESCUENTO_MINIMO calcula el porcentaje de
    descuento con division entera, si no llega el descuento es 0
    devuelve: descuento entero
    """
    if subtotal >= DESCUENTO_MINIMO:
        return subtotal * PORCENTAJE_DESCUENTO // 100
    return 0


def calcula_ventas(pedidos):
    """
    (uso de operadores, ciclos, listas anidadas, uso de funciones)
    recibe: pedidos matriz donde cada renglon es
            [fecha, nombre, detalle, total]
    suma el total de todos los pedidos y calcula el promedio por pedido
    devuelve: total_ventas entero, promedio decimal (0 si no hay pedidos)
    """
    total_ventas = 0
    for pedido in pedidos:
        total_ventas = total_ventas + pedido[HIS_TOTAL]

    if len(pedidos) > 0:
        promedio = total_ventas / len(pedidos)
    else:
        promedio = 0

    return total_ventas, promedio


"""
================== funciones auxiliares  =====================================
"""


def obtiene_categorias(menu):
    """
    (listas, listas anidadas, ciclos, condicionales)
    recibe: menu matriz donde cada renglon es [nombre, precio, categoria]
    arma una lista con las categorias del menu sin repetirlas
    devuelve: categorias lista de cadenas
    """
    categorias = []
    for renglon in menu:
        if renglon[COL_CATEGORIA] not in categorias:
            categorias.append(renglon[COL_CATEGORIA])
    return categorias


def obtiene_fecha():
    """
    (bibliotecas, manejo de cadenas, uso de funciones)
    obtiene la fecha y hora actuales con la biblioteca datetime
    devuelve: fecha cadena de texto con formato dia/mes/anio hora:minutos
    """
    ahora = datetime.now()
    return ahora.strftime("%d/%m/%Y %H:%M")


"""
================== funciones de archivos  ====================================
"""


def carga_menu():
    """
    (manejo de archivos, manejo de cadenas, listas anidadas, ciclos)
    lee el archivo menu.txt, donde cada linea tiene nombre,precio,categoria,
    y arma una matriz con un renglon por producto. Ignora las lineas con un
    formato incorrecto.
    devuelve: menu matriz donde cada renglon es [nombre, precio, categoria]
    """
    menu = []
    archivo = open(ARCHIVO_MENU, "r", encoding="utf-8")
    for linea in archivo:
        partes = linea.strip().split(",")
        if len(partes) == 3 and partes[1].isdigit():
            menu.append([partes[0], int(partes[1]), partes[2]])
    archivo.close()
    return menu


def lee_pedidos():
    """
    (manejo de archivos, manejo de cadenas, listas anidadas, ciclos)
    lee el archivo pedidos.txt, donde cada linea es un pedido guardado con el
    formato fecha|nombre|detalle|total, y arma una matriz con un renglon por
    pedido. Si el archivo todavia no existe regresa una matriz vacia.
    devuelve: pedidos matriz donde cada renglon es
              [fecha, nombre, detalle, total]
    """
    pedidos = []
    if os.path.exists(ARCHIVO_PEDIDOS):
        archivo = open(ARCHIVO_PEDIDOS, "r", encoding="utf-8")
        for linea in archivo:
            partes = linea.strip().split("|")
            if len(partes) == 4 and partes[3].isdigit():
                pedidos.append([partes[0], partes[1], partes[2],
                                int(partes[3])])
        archivo.close()
    return pedidos


def guarda_pedido(fecha, nombre, pedido, total):
    """
    (manejo de archivos, manejo de cadenas, listas anidadas, ciclos)
    recibe: fecha cadena de texto, nombre cadena de texto, pedido matriz
            donde cada renglon es [nombre, cantidad, subtotal], total entero
    agrega al final del archivo pedidos.txt una linea con la fecha, el
    cliente, el detalle de los productos y el total
    """
    productos = []
    for renglon in pedido:
        productos.append(str(renglon[PED_CANTIDAD]) + " x "
                         + renglon[PED_NOMBRE])
    detalle = "; ".join(productos)

    linea = "|".join([fecha, nombre, detalle, str(total)])
    archivo = open(ARCHIVO_PEDIDOS, "a", encoding="utf-8")
    archivo.write(linea + "\n")
    archivo.close()


"""
================== funciones de pantalla  ====================================
"""


def muestra_menu_principal():
    """
    (manejo de cadenas, uso de funciones)
    imprime en pantalla el menu principal del programa
    """
    print("\n" + " TAQUERIA ".center(30, "="))
    print("1. Ver menu completo")
    print("2. Ver menu por categoria")
    print("3. Hacer un pedido")
    print("4. Recomendacion sorpresa")
    print("5. Historial de pedidos")
    print("6. Ventas totales")
    print("7. Salir")


def muestra_menu(menu, categoria=""):
    """
    (matrices, manejo de cadenas, ciclos, condicionales)
    recibe: menu matriz donde cada renglon es [nombre, precio, categoria],
            categoria cadena de texto (opcional)
    imprime en pantalla los productos con su numero, precio y categoria. Si
    se recibe una categoria solo imprime los productos de esa categoria.
    """
    if categoria == "":
        print("\n----- Menu de productos -----")
    else:
        print("\n----- Menu: " + categoria + " -----")

    for i in range(len(menu)):
        if categoria == "" or menu[i][COL_CATEGORIA] == categoria:
            numero = str(i + 1).rjust(2) + ". "
            linea = formatea_linea(menu[i][COL_NOMBRE], menu[i][COL_PRECIO])
            print(numero + linea + "  " + menu[i][COL_CATEGORIA])


def muestra_resumen(nombre, fecha, pedido, subtotal, descuento, total):
    """
    (matrices, manejo de cadenas, ciclos, condicionales)
    recibe: nombre cadena de texto, fecha cadena de texto, pedido matriz
            donde cada renglon es [nombre, cantidad, subtotal], subtotal,
            descuento y total valores numericos
    imprime en pantalla el ticket con el cliente, la fecha, cada producto del
    pedido, el descuento (si hubo) y el total a pagar
    """
    print("\n----- Resumen de tu pedido -----")
    print("Cliente:", nombre)
    print("Fecha:", fecha)
    for renglon in pedido:
        texto = str(renglon[PED_CANTIDAD]) + " x " + renglon[PED_NOMBRE]
        print(formatea_linea(texto, renglon[PED_SUBTOTAL]))
    print("-" * (ANCHO_TEXTO + ANCHO_PRECIO))
    if descuento > 0:
        print(formatea_linea("Subtotal", subtotal))
        etiqueta = "Menos descuento (" + str(PORCENTAJE_DESCUENTO) + "%)"
        print(formatea_linea(etiqueta, descuento))
    print(formatea_linea("TOTAL", total))


def muestra_historial():
    """
    (manejo de archivos, matrices, manejo de cadenas, ciclos, condicionales)
    imprime en pantalla todos los pedidos guardados en pedidos.txt
    """
    pedidos = lee_pedidos()

    if len(pedidos) == 0:
        print("\nAun no hay pedidos guardados")
    else:
        print("\n----- Historial de pedidos -----")
        for pedido in pedidos:
            nombre = pedido[HIS_NOMBRE].ljust(ANCHO_NOMBRE)
            print(pedido[HIS_FECHA] + "  " + nombre
                  + "$" + str(pedido[HIS_TOTAL]))
            print("    " + pedido[HIS_DETALLE])


def muestra_ventas():
    """
    (manejo de archivos, operadores, uso de funciones, condicionales)
    imprime en pantalla cuantos pedidos se han hecho, el total vendido y el
    promedio por pedido, usando los pedidos guardados en pedidos.txt
    """
    pedidos = lee_pedidos()

    if len(pedidos) == 0:
        print("\nAun no hay pedidos guardados")
    else:
        total_ventas, promedio = calcula_ventas(pedidos)
        print("\n----- Ventas totales -----")
        print("Pedidos realizados:", len(pedidos))
        print("Total vendido: $" + str(total_ventas))
        print("Promedio por pedido: $" + str(round(promedio, 2)))


def muestra_sorpresa(menu):
    """
    (bibliotecas, listas anidadas, manejo de cadenas, uso de funciones)
    recibe: menu matriz donde cada renglon es [nombre, precio, categoria]
    elige un producto al azar con la biblioteca random y lo recomienda
    """
    producto = random.choice(menu)
    print("\n¡Hoy te recomendamos!")
    linea = formatea_linea(producto[COL_NOMBRE], producto[COL_PRECIO])
    print(linea + "  " + producto[COL_CATEGORIA])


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
    repite el menu hasta que el usuario ya no quiera agregar productos.
    Valida cada opcion y cantidad capturada y acumula el total del pedido.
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


def muestra_por_categoria(menu):
    """
    (listas, ciclos, condicionales, uso de funciones)
    recibe: menu matriz donde cada renglon es [nombre, precio, categoria]
    muestra las categorias disponibles, pide al usuario que elija una y
    muestra solo los productos de esa categoria
    """
    categorias = obtiene_categorias(menu)

    print("\n----- Categorias -----")
    for i in range(len(categorias)):
        print(str(i + 1) + ". " + categorias[i])

    opcion = input("\nElige el numero de la categoria: ").strip()
    if valida_opcion(opcion, len(categorias)):
        muestra_menu(menu, categorias[int(opcion) - 1])
    else:
        print("Opcion invalida, elige un numero de la lista")


def realiza_pedido(menu):
    """
    (uso de funciones, condicionales, operadores, manejo de archivos)
    recibe: menu matriz donde cada renglon es [nombre, precio, categoria]
    pide el nombre, toma el pedido, calcula el descuento y el total, muestra
    el resumen y guarda el pedido en el archivo pedidos.txt
    """
    nombre = pide_nombre()
    pedido, subtotal = toma_pedido(menu)

    if len(pedido) > 0:
        fecha = obtiene_fecha()
        descuento = calcula_descuento(subtotal)
        total = subtotal - descuento
        muestra_resumen(nombre, fecha, pedido, subtotal, descuento, total)
        guarda_pedido(fecha, nombre, pedido, total)
        print("\nTu pedido quedo registrado")
    else:
        print("\nNo agregaste ningun producto")


def ejecuta_programa(menu):
    """
    (uso de funciones, condicionales, ciclos)
    recibe: menu matriz donde cada renglon es [nombre, precio, categoria]
    funcion de integracion, muestra el menu principal una y otra vez y llama
    a la funcion que corresponde a la opcion elegida, hasta que el usuario
    elija salir
    """
    opcion = ""

    while opcion != OPCION_SALIR:
        muestra_menu_principal()
        opcion = input("Elige una opcion: ").strip()

        if opcion == "1":
            muestra_menu(menu)
        elif opcion == "2":
            muestra_por_categoria(menu)
        elif opcion == "3":
            realiza_pedido(menu)
        elif opcion == "4":
            muestra_sorpresa(menu)
        elif opcion == "5":
            muestra_historial()
        elif opcion == "6":
            muestra_ventas()
        elif opcion == OPCION_SALIR:
            print("\n¡Gracias por visitarnos! Buen provecho")
        else:
            print("Opcion invalida, elige un numero del 1 al 7")


"""
========  parte principal del programa =======================================
"""

if os.path.exists(ARCHIVO_MENU):
    menu_productos = carga_menu()
    if len(menu_productos) > 0:
        ejecuta_programa(menu_productos)
    else:
        print("El archivo menu.txt esta vacio o tiene un formato incorrecto")
else:
    print("No se encontro el archivo menu.txt en la carpeta del programa")
