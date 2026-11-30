# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programacion (213022) - Fase 5 Evaluacion Final POA
# Estudiante: Juan Pablo Cubillos Aya
# Grupo: 213022_2204
# Programa: Ingenieria de Sistemas | Centro: CEAD Fusagasuga
# Problema 3: Control de inventario y reabastecimiento


def calcular_cantidad_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0
    return cantidad_pedir


def main():
    inventario = [
        ["ART-01", "Resma Papel Carta", 4, 15],
        ["ART-02", "Carpeta Legajadora", 20, 10],
        ["ART-03", "Tinta Negra Impresora", 2, 8],
        ["ART-04", "Esfero Tinta Negra", 12, 12],
        ["ART-05", "Block Cuadriculado", 3, 10],
    ]

    print("=" * 68)
    print("INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 68)
    print(
        f"{'CODIGO':<10} | {'ARTICULO':<22} | {'ACTUAL':<8} | {'MINIMO':<8} | {'A PEDIR':<8}"
    )
    print("-" * 68)

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_pedido(stock_actual, stock_minimo)
        print(
            f"{codigo:<10} | {nombre:<22} | {stock_actual:<8} | {stock_minimo:<8} | {cantidad_pedir:<8}"
        )

    print("=" * 68)


if __name__ == "__main__":
    main()