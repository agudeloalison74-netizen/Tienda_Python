from productos import ver_productos, obtener_producto
from pedidos import agregar_al_pedido, mostrar_pedido, calcular_total
from historial import guardar_historial, mostrar_historial

pedido = []

while True:
    print("\n--- TIENDA ---")
    print("1. Ver productos")
    print("2. Agregar producto al pedido")
    print("3. Listar mi pedido")
    print("4. Finalizar compra")
    print("5. Ver historial de compras")
    print("6. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        ver_productos()

    elif opcion == "2":
        ver_productos()
        opcion_producto = int(input("Seleccione el número del producto: "))
        producto = obtener_producto(opcion_producto)

        if producto:
            cantidad = int(input("Ingrese la cantidad: "))
            agregar_al_pedido(pedido, producto, cantidad)
        else:
            print("Producto no válido")

    elif opcion == "3":
        mostrar_pedido(pedido)

    elif opcion == "4":
        if pedido:
            total = calcular_total(pedido)
            guardar_historial(pedido, total)
            pedido.clear()
            print("Compra realizada con éxito")
        else:
            print("El pedido está vacío")

    elif opcion == "5":
        mostrar_historial()

    elif opcion == "6":
        print("Saliendo del programa...")
        break

    else:
        print("Opción inválida")