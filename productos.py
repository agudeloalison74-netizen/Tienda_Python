def ver_productos():
    print("\n--- LISTA DE PRODUCTOS ---")
    print("1. Pan - $1000")
    print("2. Leche - $2000")
    print("3. Huevos - $500")


def obtener_producto(opcion):
    productos = {
        1: {"nombre": "Pan", "precio": 1000},
        2: {"nombre": "Leche", "precio": 2000},
        3: {"nombre": "Huevos", "precio": 500}
    }
    return productos.get(opcion, None)