def agregar_al_pedido(pedido, producto, cantidad):
    total = producto["precio"] * cantidad
    pedido.append({
        "nombre": producto["nombre"],
        "cantidad": cantidad,
        "precio": producto["precio"],
        "total": total
    })
    print("Producto agregado al pedido")


def mostrar_pedido(pedido):
    print("\n--- MI PEDIDO ---")
    if not pedido:
        print("No hay productos")
        return

    total_general = 0

    for item in pedido:
        print(f"{item['nombre']} | Cantidad: {item['cantidad']} | Precio: {item['precio']} | Total: {item['total']}")
        total_general += item["total"]

    print("TOTAL A PAGAR:", total_general)


def calcular_total(pedido):
    return sum(item["total"] for item in pedido)