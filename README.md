# Proyecto Sistema de Taquería
Github para mi proyecto de Fundamentos de la Programación (Grupo 601)

## Contexto
Pedir en una taquería es algo que todos hemos hecho, se revisa el menú, se eligen los tacos y las bebidas, se dice cuántos se quieren de cada uno y al final se paga el total. Cuando el negocio crece, también hace falta llevar un registro de lo que se vende.

Este programa es un sistema de pedidos para una taquería, hecho en Python 3 y que corre en la terminal. Carga los productos desde un archivo de texto, muestra un menú principal con varias opciones (ver el menú completo o por categoría, hacer un pedido, recibir una recomendación random, consultar historial y ver las ventas totales), valida todo lo que el usuario escribe, aplica un descuento en compras grandes y guarda cada pedido en un archivo con su fecha y hora.

## Instrucciones
Descarga la carpeta del proyecto, ábrela en la terminal y escribe:

```
python3 taqueria.py
```

Importante que `taqueria.py` y `menu.txt` estén en la misma carpeta. El archivo `pedidos.txt` aparece solo cuando se guarda el primer pedido.

Al correr sale un menú con estas opciones:

| Opción | Qué hace |
| ------ | -------- |
| 1. Ver menú completo | Muestra todos los productos con su precio. |
| 2. Ver menú por categoría | Te deja elegir tacos, bebidas, etc. y ver solo esos. |
| 3. Hacer un pedido | Te pide tu nombre, agregas lo que quieras y al final te da tu ticket. |
| 4. Recomendación sorpresa | Te recomienda un producto al azar. |
| 5. Historial de pedidos | Muestra los pedidos que ya se guardaron. |
| 6. Ventas totales | Cuántos pedidos van, cuánto se ha vendido y el promedio. |
| 7. Salir | Cierra el programa. |

Dos cosas que tienes que saber: si tu compra llega a $150 se te descuenta el 10%, y cada pedido se guarda solo, con su fecha y hora.

## Pseudocódigo

```
INICIO
Importar bibliotecas: os, random, datetime

Definir constantes:
- rutas de los archivos menu.txt y pedidos.txt
- columnas de las matrices del menu, del pedido y del historial
- anchos de pantalla, descuento minimo y porcentaje de descuento

Funcion valida_opcion(opcion, total_opciones):
    SI opcion es un numero:
        SI el numero esta entre 1 y total_opciones:
            Return verdadero
    Return falso

Funcion valida_cantidad(cantidad):
    SI cantidad es un numero:
        SI cantidad > 0:
            Return verdadero
    Return falso

Funcion valida_nombre(nombre):
    Quitar los espacios del nombre
    Return verdadero si lo que queda son solo letras

Funcion limpia_nombre(nombre):
    Quitar espacios sobrantes y poner mayuscula inicial a cada palabra
    Return nombre limpio

Funcion formatea_linea(texto, valor):
    Alinear el texto a la izquierda y el precio a la derecha
    Return linea

Funcion calcula_subtotal(precio, cantidad):
    Return precio * cantidad

Funcion calcula_descuento(subtotal):
    SI subtotal >= DESCUENTO_MINIMO:
        Return subtotal * PORCENTAJE_DESCUENTO // 100
    Return 0

Funcion calcula_ventas(pedidos):
    total_ventas = 0
    PARA cada pedido de la matriz:
        total_ventas = total_ventas + total del pedido
    SI hay pedidos:
        promedio = total_ventas / cantidad de pedidos
    SINO:
        promedio = 0
    Return total_ventas, promedio

Funcion obtiene_categorias(menu):
    categorias = lista vacia
    PARA cada renglon del menu:
        SI su categoria no esta en categorias:
            Agregarla a categorias
    Return categorias

Funcion obtiene_fecha():
    Return fecha y hora actuales como texto

Funcion carga_menu():
    menu = matriz vacia
    Abrir menu.txt en modo lectura
    PARA cada linea del archivo:
        Separar la linea por comas
        SI tiene 3 partes y el precio es un numero:
            Agregar el renglon (nombre, precio, categoria) a menu
    Cerrar el archivo
    Return menu

Funcion lee_pedidos():
    pedidos = matriz vacia
    SI existe pedidos.txt:
        Abrir pedidos.txt en modo lectura
        PARA cada linea del archivo:
            Separar la linea por "|"
            SI tiene 4 partes y el total es un numero:
                Agregar el renglon (fecha, nombre, detalle, total)
        Cerrar el archivo
    Return pedidos

Funcion guarda_pedido(fecha, nombre, pedido, total):
    Armar el detalle uniendo "cantidad x producto" de cada renglon
    Abrir pedidos.txt en modo agregar
    Escribir una linea: fecha|nombre|detalle|total
    Cerrar el archivo

Funcion muestra_menu_principal():
    Mostrar las 7 opciones del programa

Funcion muestra_menu(menu, categoria):
    PARA cada renglon del menu:
        SI no hay categoria o el renglon es de esa categoria:
            Mostrar numero, nombre, precio y categoria

Funcion muestra_resumen(nombre, fecha, pedido, subtotal, descuento, total):
    Mostrar cliente y fecha
    PARA cada renglon del pedido:
        Mostrar cantidad, producto y subtotal
    SI hubo descuento:
        Mostrar subtotal y descuento
    Mostrar total

Funcion muestra_historial():
    pedidos = lee_pedidos()
    SI no hay pedidos:
        Mostrar "Aun no hay pedidos guardados"
    SINO:
        PARA cada pedido:
            Mostrar fecha, nombre, total y detalle

Funcion muestra_ventas():
    pedidos = lee_pedidos()
    SI no hay pedidos:
        Mostrar "Aun no hay pedidos guardados"
    SINO:
        total_ventas, promedio = calcula_ventas(pedidos)
        Mostrar cantidad de pedidos, total vendido y promedio

Funcion muestra_sorpresa(menu):
    producto = elegir un renglon al azar del menu
    Mostrar el producto recomendado

Funcion pide_nombre():
    Pedir nombre al usuario
    MIENTRAS el nombre no sea valido:
        Mostrar "Nombre invalido"
        Pedir nombre al usuario
    Return nombre limpio

Funcion toma_pedido(menu):
    pedido = matriz vacia
    total = 0
    seguir = "s"
    MIENTRAS seguir sea "s":
        Mostrar el menu
        Pedir opcion al usuario
        SI la opcion es valida:
            Pedir cantidad al usuario
            SI la cantidad es valida:
                subtotal = calcula_subtotal(precio, cantidad)
                total = total + subtotal
                Agregar el renglon (producto, cantidad, subtotal) al pedido
            SINO:
                Mostrar "Cantidad invalida"
        SINO:
            Mostrar "Opcion invalida"
        Preguntar si desea agregar otro producto
    Return pedido, total

Funcion muestra_por_categoria(menu):
    categorias = obtiene_categorias(menu)
    Mostrar las categorias numeradas
    Pedir opcion al usuario
    SI la opcion es valida:
        muestra_menu(menu, categoria elegida)
    SINO:
        Mostrar "Opcion invalida"

Funcion realiza_pedido(menu):
    nombre = pide_nombre()
    pedido, subtotal = toma_pedido(menu)
    SI el pedido tiene productos:
        fecha = obtiene_fecha()
        descuento = calcula_descuento(subtotal)
        total = subtotal - descuento
        muestra_resumen(nombre, fecha, pedido, subtotal, descuento, total)
        guarda_pedido(fecha, nombre, pedido, total)
    SINO:
        Mostrar "No agregaste ningun producto"

Funcion ejecuta_programa(menu):
    opcion = ""
    MIENTRAS opcion no sea "7":
        muestra_menu_principal()
        Pedir opcion al usuario
        SI opcion es "1":
            muestra_menu(menu)
        SINO SI opcion es "2":
            muestra_por_categoria(menu)
        SINO SI opcion es "3":
            realiza_pedido(menu)
        SINO SI opcion es "4":
            muestra_sorpresa(menu)
        SINO SI opcion es "5":
            muestra_historial()
        SINO SI opcion es "6":
            muestra_ventas()
        SINO SI opcion es "7":
            Mostrar mensaje de despedida
        SINO:
            Mostrar "Opcion invalida"

PROGRAMA PRINCIPAL:
    SI existe menu.txt:
        menu = carga_menu()
        SI menu tiene productos:
            ejecuta_programa(menu)
        SINO:
            Mostrar "El archivo menu.txt esta vacio o con formato incorrecto"
    SINO:
        Mostrar "No se encontro el archivo menu.txt"
FIN
```
## Referencias

Python Software Foundation. (s. f.-a). *Built-in Types*. Documentación de Python. https://docs.python.org/es/3/library/stdtypes.html

Python Software Foundation. (s. f.-b). *datetime — Tipos básicos de fecha y hora*. Documentación de Python. https://docs.python.org/es/3/library/datetime.html

Python Software Foundation. (s. f.-c). *os — Interfaces misceláneas del sistema operativo*. Documentación de Python. https://docs.python.org/es/3/library/os.html

Python Software Foundation. (s. f.-d). *os.path — Manipulaciones comunes de nombre de ruta*. Documentación de Python. https://docs.python.org/es/3/library/os.path.html

Python Software Foundation. (s. f.-e). *random — Generar números pseudoaleatorios*. Documentación de Python. https://docs.python.org/es/3/library/random.html

## Métodos de cadenas utilizados

**isdigit().** Revisa que todos los caracteres sean dígitos y que haya por lo menos uno, y regresa `True` o `False` (Python Software Foundation, s. f.-a). Lo uso en `valida_opcion` y `valida_cantidad` porque `input()` siempre da texto, y convertir algo como "hola" con `int()` hace que el programa se caiga. Por eso primero reviso con `isdigit()` y solo si da `True` lo convierto. Como el `0` cuenta como dígito, en la cantidad también reviso que sea mayor a 0.

**isalpha().** Funciona igual que isdigit, pero con letras (Python Software Foundation, s. f.-a). Lo uso en `valida_nombre`. Como el espacio no es una letra, primero lo quito con `.replace(" ", "")`, para que "Juan Perez" sí pase. Si el nombre está vacío o tiene números, da `False` y el programa lo vuelve a pedir.

**ljust() y rjust().** Rellenan con espacios hasta un ancho fijo: `ljust` pega el texto a la izquierda y `rjust` a la derecha (Python Software Foundation, s. f.-a). En `formatea_linea` uso `ljust(22)` para el nombre del producto y `rjust(6)` para el precio, así los precios quedan alineados en el menú y en el ticket. También uso `rjust(2)` en el número de cada producto, para que el 9 quede alineado con el 10, y `ljust(20)` en los nombres del historial.
