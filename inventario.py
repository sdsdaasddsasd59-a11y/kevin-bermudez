def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve las unidades necesarias para llegar al stock mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def main():
    # Cada fila contiene: [código, nombre, stock actual, stock mínimo].
    inventario = [
        ["A001", "Cuaderno", 4, 10],
        ["A002", "Lápiz", 12, 12],
        ["A003", "Borrador", 16, 10],
        ["A004", "Regla", 0, 8],
        ["A005", "Carpeta", 9, 10],
        ["A006", "Marcador", 0, 0],
    ]

    print("Informe de reabastecimiento")
    print(f"{'Artículo':<20} Cantidad a pedir")
    for _, nombre, stock_actual, stock_minimo in inventario:
        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<20} {cantidad}")


if __name__ == "__main__":
    main()
