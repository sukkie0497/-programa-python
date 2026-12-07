# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 2: Promoción en el menú de un restaurante

Autor: Gloria Stefanny Tellez Pineda
Grupo: 213022_863

Descripción:
El restaurante guarda su menú en una matriz (lista de listas) con el formato
[Nombre del producto, Categoría, Precio base].
El programa aplica un 15 % de descuento a los productos que pertenezcan a la
categoría objetivo Y cuyo precio base sea mayor al umbral establecido.
Si no se cumplen las dos condiciones, se mantiene el precio base.
"""

# ---------------------------------------------------------------
# CONSTANTES (valores definidos previamente por el restaurante)
# ---------------------------------------------------------------
CATEGORIA_OBJETIVO = "Plato fuerte"   # categoría que entra en promoción
UMBRAL_PRECIO = 25000                 # el precio base debe ser MAYOR a este valor
PORCENTAJE_DESCUENTO = 15             # 15 % de descuento

# ---------------------------------------------------------------
# DATOS INICIALES: matriz del menú
# Cada fila: [Nombre del producto, Categoría, Precio base]
# ---------------------------------------------------------------
menu = [
    ["Bandeja paisa",       "Plato fuerte", 32000],
    ["Ajiaco santafereño",  "Plato fuerte", 28000],
    ["Sobrebarriga",        "Plato fuerte", 25000],
    ["Arroz con pollo",     "Plato fuerte", 22000],
    ["Empanadas x3",        "Entrada",      9000],
    ["Patacones con hogao", "Entrada",      12000],
    ["Picada para compartir", "Entrada",    38000],
    ["Limonada de coco",    "Bebida",       8500],
    ["Jugo natural",        "Bebida",       6000],
    ["Postre tres leches",  "Postre",       9500],
]


# ---------------------------------------------------------------
# MÓDULO 1: función que calcula el precio final de un producto
# ---------------------------------------------------------------
def calcular_precio_final(categoria, precio_base):
    """Devuelve el precio final del producto después de la promoción."""
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        descuento = precio_base * PORCENTAJE_DESCUENTO / 100
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base
    return precio_final


# ---------------------------------------------------------------
# MÓDULO 2: función auxiliar para mostrar el dinero con formato
# Ejemplo: 27200 -> $27.200
# ---------------------------------------------------------------
def formato_pesos(valor):
    """Convierte un número en texto con signo $ y separador de miles."""
    return "$" + format(round(valor), ",").replace(",", ".")


# ---------------------------------------------------------------
# MÓDULO 3: procedimiento que recorre la matriz y muestra el informe
# ---------------------------------------------------------------
def mostrar_informe(matriz):
    """Recorre el menú, calcula cada precio final y muestra el informe."""
    print("=" * 70)
    print("      RESTAURANTE - MENÚ CON PROMOCIÓN DEL", str(PORCENTAJE_DESCUENTO) + " %")
    print("=" * 70)
    print("Categoría en promoción:", CATEGORIA_OBJETIVO)
    print("Aplica si el precio base es mayor a:", formato_pesos(UMBRAL_PRECIO))
    print("-" * 70)
    print(f"{'Producto':<24}{'Categoría':<14}{'Precio base':>12}{'Precio final':>14}")
    print("-" * 70)

    productos_con_descuento = 0

    for fila in matriz:
        nombre = fila[0]
        categoria = fila[1]
        precio_base = fila[2]

        precio_final = calcular_precio_final(categoria, precio_base)

        marca = ""
        if precio_final < precio_base:
            marca = " *"
            productos_con_descuento = productos_con_descuento + 1

        print(f"{nombre:<24}{categoria:<14}{formato_pesos(precio_base):>12}"
              f"{formato_pesos(precio_final):>14}{marca}")

    print("-" * 70)
    print("(*) Producto con promoción aplicada")
    print("Total de productos en el menú:", len(matriz))
    print("Productos con descuento:", productos_con_descuento)
    print("=" * 70)


# ---------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------
mostrar_informe(menu)
