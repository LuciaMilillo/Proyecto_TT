print("\nBienvenido")

menu = """
    ***** Menú de opciones *****
    1. Agregar un producto
    2. Mostrar todos los productos
    3. Buscar un producto
    4. Eliminar un producto
    5. Salir
    ****************************
"""
producto_1 = ["Harina", "Almacen", 60]
producto_2 = ["Arroz", "Almacen", 30]
producto_3 = ["Leche", "Lacteos", 55]
producto_4 = ["Detergente", "Limpieza", 27]
producto_5 = ["Atún Desmenuzado en Aceite", "Conserva", 15]


listado_productos = [producto_1, producto_2, producto_3, producto_4, producto_5]


while True:
    print(menu)
    opcion = input("Seleccione una opcíon para continuar: ")

    match opcion:
        case "1":
            print("\nIngresando un nuevo producto...")
            producto = input("\nIngrese un producto: ").title().strip()

            while not producto:
                print(
                    "\nEl nombre del producto no puede estar vacío. Pruebe reingresar"
                )
                producto = input("Ingrese un productos: ").title().strip()

            categoria = input("\nIngrese una categoría: ").title().strip()
            while not categoria:
                print(
                    "\nLa categoría del producto no puede estar vacía. Pruebe reingresar"
                )
                categoria = input("Ingrese una categoría: ").title().strip()

            precio = input("\nIngrese la cantidad de Precio: ").strip()

            while not precio or not precio.isdigit():
                print(
                    "\nLa unidad del producto no puede estar vacía y debe ser un número entero. Pruebe reingresar"
                )
                precio = input("\nIngrese la cantidad de Precio: ").strip()
                precio = int(precio)

            producto_nuevo = [producto, categoria, precio]
            listado_productos.append(producto_nuevo)
            print(f"El producto '{producto}' ha sido agregado.")

        case "2":
            print("\nMostrando todos los productos:\n")
            for producto in listado_productos:
                print(
                    f"Producto: {producto[0]} - Categoría: {producto[1]} - Precio: {producto[2]}"
                )

        case "3":
            print("\nBuscando producto...")
            buscar_producto = input("\nIngrese el producto que desea buscar: ")
            for producto in listado_productos:
                if producto[0].lower() == buscar_producto.lower():
                    print(
                        f"Producto: {producto[0]} - Categoría: {producto[1]} - Precio: {producto[2]}"
                    )
                    break

        case "4":
            print("\nEliminar un producto:")

            if len(listado_productos) == 0:
                print("No hay productos registrados para eliminar.")
                continue

            for i in range(len(listado_productos)):
                print(
                    f"{i + 1}. {listado_productos[i][0]} - Categoría: {listado_productos[i][1]} - Precio: {listado_productos[i][2]}"
                )

            opcion = input("\nIngrese el número del producto que desea eliminar: ")

            if opcion.isdigit():
                opcion = int(opcion)

                if 1 <= opcion <= len(listado_productos):
                    producto = listado_productos[opcion - 1]

                    print("\nHa seleccionado el siguiente producto para eliminar:")
                    print(f" Producto: {producto[0]}")
                    print(f" Categoría: {producto[1]}")
                    print(f" Precio: {producto[2]}")

                    confirmar = input(
                        "\n¿Está seguro de que desea eliminar este producto? (si/no): "
                    ).lower()

                    if confirmar == "si":
                        eliminado = listado_productos.pop(opcion - 1)
                        print(f"\n Producto '{eliminado[0]}' eliminado correctamente.")
                    else:
                        print("\n Eliminación cancelada.")
                else:
                    print("\n Opción incorrecta. Intente de nuevo.")
            else:
                print("\n Debe ingresar un número válido.")

        case "5":

            confirmar = input(
                "\n¿Está seguro de que desea salir del sistema? (si/no): "
            ).lower()

            if confirmar == "si":
                print("\nSaliendo...\tHasta pronto")
                break
            else:
                print("\n Volviendo al menú...")

        case _:
            print("\nOpción incorrecta. Intente de nuevo.")
