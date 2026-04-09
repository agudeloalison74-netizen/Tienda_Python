def guardar_historial(pedido, total):
    with open("historial.txt", "a") as archivo:
        archivo.write("---- NUEVA COMPRA ----\n")
        for item in pedido:
            archivo.write(f"{item['nombre']} | Cantidad: {item['cantidad']} | Precio: {item['precio']} | Total: {item['total']}\n")
        archivo.write(f"TOTAL COMPRA: {total}\n\n")


def mostrar_historial():
    print("\n--- HISTORIAL DE COMPRAS ---")
    try:
        with open("historial.txt", "r") as archivo:
            contenido = archivo.read()
            if contenido:
                print(contenido)
            else:
                print("No hay compras registradas")
    except FileNotFoundError:
        print("No existe historial aún")