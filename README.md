# Proyecto Sistema de Taquería
Github para mi proyecto de Fundamentos de la Programación (Grupo 601)

## Contexto
Pedir en una taquería es algo que todos hemos hecho, se revisa el menú, se eligen los tacos y las bebidas, se dice cuántos se quieren de cada uno y al final se paga el total. Cuando el negocio crece, también hace falta llevar un registro de lo que se vende.

Este programa es un sistema de pedidos para una taquería, hecho en Python 3 y que corre en la terminal. Carga los productos desde un archivo de texto, muestra un menú principal con varias opciones (ver el menú completo o por categoría, hacer un pedido, recibir una recomendación random, consultar historial y ver las ventas totales), valida todo lo que el usuario escribe, aplica un descuento en compras grandes y guarda cada pedido en un archivo con su fecha y hora.

## Pseudocódigo

```
INICIO
Definir constantes del menu:
-NOMBRES_PRODUCTOS: lista con el nomber de cada producto
-PRECIOS_PRODUCTOS: lista con el precio de cada producto

Funcion valida_opcion(opcion, total_productos):
  if opcion es un numero:
    if el numero esta entre el 1 y el total de productos:
      return true
  return false

Funcion valida_cantidad(cantidad):
  If cantidad es un numero:
    If cantidad > 0:
      return true
  return false

Funcion calcula_subtotal(precio, cantidad):
  return precio * cantidad

Funcion muestra_menu(nombres, precios):
  for cada producto de la lista:
    mostrar su numero, nombre y precio

Funcion muestra_resumen(pedido, total):
  for cada producto del pedido:
    Mostrar el producto
  Mostrar el total a pagar

Funcion toma_pedido(nombres, precios):
  Pedido = lista vacia
  total = 0
  seguir = "s"
  while seguir sea "s":
    mostrar el menu
    pedir opcion al usuario
    if la opcion es valida:
      pedir cantidad al usuario
      if la cantidad es valida:
        subtotal = calcula_subtotal(precio, cantidad)
        total = total + subtotal
        agregar el producto al pedido
      elif:
        mostrar "cantidad invalida"
    elif:
      mostrar "opcion invalida"
    preguntar si desea agregar otro producto
  return pedido, total

PROGRAMA PRINCIPAL:
  pedido, total = toma_pedido(NOMBRES_PRODUCTOS, PRECIOS_PRODUCTOS)
  muestra_resumen(pedido, total)
  Mostrar mensaje de despedida (¡Provecho!, Gracias por su pedido, etc.)
FIN
```
