# FASE 5 - EVALUACION FINAL POA
# Problema 2: Descuentos a productos de un restaurante
# Estudiante: Alexander Cañizares

# Matriz: [Nombre del producto, Categoria, Precio base]
MENU = [
    ["Hamburguesa clasica", "Plato fuerte", 28000],
    ["Pasta Alfredo", "Plato fuerte", 35000],
    ["Pollo a la plancha", "Plato fuerte", 32000],
    ["Ensalada fresca", "Entrada", 18000],
    ["Sopa del dia", "Entrada", 14000],
    ["Brownie con helado", "Postre", 22000],
    ["Limonada natural", "Bebida", 9000],
    ["Jugo de mango", "Bebida", 12000]
]

# Criterios definidos para este ejercicio
CATEGORIA_OBJETIVO = "Plato fuerte"
UMBRAL_PRECIO = 30000
PORCENTAJE_DESCUENTO = 0.15


def calcular_precio_final(producto, categoria, precio_base):
    """Calcula el precio final y el descuento, si corresponde."""
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        descuento = precio_base * PORCENTAJE_DESCUENTO
        precio_final = precio_base - descuento
        aplica_descuento = True
    else:
        descuento = 0
        precio_final = precio_base
        aplica_descuento = False

    return precio_final, descuento, aplica_descuento


def mostrar_menu_con_promociones(matriz_menu):
    """Recorre el menu y muestra los precios y descuentos."""
    print("\n========== MENU DEL RESTAURANTE ==========")
    print(f"Promocion: {PORCENTAJE_DESCUENTO * 100:.0f}% para "
          f"{CATEGORIA_OBJETIVO} con precio mayor a ${UMBRAL_PRECIO:,.0f}")
    print("-" * 65)

    for fila in matriz_menu:
        nombre, categoria, precio_base = fila

        try:
            precio_base = float(precio_base)
            if precio_base < 0:
                raise ValueError("El precio no puede ser negativo.")

            precio_final, descuento, aplica = calcular_precio_final(
                nombre, categoria, precio_base
            )

            print(f"Producto: {nombre}")
            print(f"Categoria: {categoria}")
            print(f"Precio base: ${precio_base:,.0f}")
            print(f"Aplica descuento: {'Si' if aplica else 'No'}")
            print(f"Descuento: ${descuento:,.0f}")
            print(f"Precio final: ${precio_final:,.0f}")
            print("-" * 65)

        except (ValueError, TypeError) as error:
            print(f"Error al procesar {nombre}: {error}")


if __name__ == "__main__":
    mostrar_menu_con_promociones(MENU)