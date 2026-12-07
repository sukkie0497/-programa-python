# Fase 5 – Evaluación Final POA · Problema 2

Curso **Fundamentos de Programación (213022)** – UNAD.

## Problema
Un restaurante gestiona su menú en una matriz `[Nombre del producto, Categoría, Precio base]`.
El programa aplica un **15 % de descuento** a los productos que:

- pertenecen a la categoría objetivo (`"Plato fuerte"`), **y**
- tienen un precio base **mayor** a `$25.000`.

Si no se cumplen las dos condiciones, se mantiene el precio base.

## Cómo ejecutarlo
```bash
python problema2_menu_promocion.py
```

## Estructuras usadas
- Matriz (lista de listas) con 10 productos.
- Función `calcular_precio_final(categoria, precio_base)` con la regla de negocio.
- Ciclo `for` para recorrer la matriz.
- Condicionales `if / else` con el operador lógico `and`.

## Salida
```
======================================================================
      RESTAURANTE - MENÚ CON PROMOCIÓN DEL 15 %
======================================================================
Categoría en promoción: Plato fuerte
Aplica si el precio base es mayor a: $25.000
----------------------------------------------------------------------
Producto                Categoría      Precio base  Precio final
----------------------------------------------------------------------
Bandeja paisa           Plato fuerte       $32.000       $27.200 *
Ajiaco santafereño      Plato fuerte       $28.000       $23.800 *
Sobrebarriga            Plato fuerte       $25.000       $25.000
Arroz con pollo         Plato fuerte       $22.000       $22.000
Empanadas x3            Entrada             $9.000        $9.000
Patacones con hogao     Entrada            $12.000       $12.000
Picada para compartir   Entrada            $38.000       $38.000
Limonada de coco        Bebida              $8.500        $8.500
Jugo natural            Bebida              $6.000        $6.000
Postre tres leches      Postre              $9.500        $9.500
----------------------------------------------------------------------
(*) Producto con promoción aplicada
Total de productos en el menú: 10
Productos con descuento: 2
======================================================================
```

Autor: Gloria Stefanny Tellez Pineda · Grupo 213022_863
