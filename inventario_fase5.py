# Problema 3: Reabastecimiento de Inventario
# Estudiante: Leticia de la hoz santodomingo

inventario = [
    ["ART-001", "Lápices HB", 45, 50],
    ["ART-002", "Cuadernos A4", 120, 80],
    ["ART-003", "Borradores", 15, 30],
    ["ART-004", "Sacapuntas", 8, 20],
    ["ART-005", "Marcadores", 60, 40]
]

def calcular_pedido(actual, minimo):
    if actual < minimo:
        return minimo - actual
    return 0

print("INFORME DE REABASTECIMIENTO")
print("Artículo           | Cantidad a pedir")
print("------------------------------------")

for articulo in inventario:
    cod, nom, actual, minimo = articulo
    cant = calcular_pedido(actual, minimo)
    print(nom, "          |", cant)

print("------------------------------------")
print("Proceso finalizado")
