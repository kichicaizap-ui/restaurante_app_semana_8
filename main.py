from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def mostrar_menu() -> None:
    """
    Muestra el menú principal.
    """

    print("\n========================================")
    print("        SISTEMA DE RESTAURANTE")
    print("========================================")
    print("1. Registrar producto")
    print("2. Registrar bebida")
    print("3. Registrar cliente")
    print("----------------------------------------")
    print("4. Listar productos")
    print("5. Listar clientes")
    print("----------------------------------------")
    print("6. Salir")
    print("========================================")


def registrar_producto(restaurante: Restaurante) -> None:
    """
    Solicita los datos de un producto.
    """

    print("\n--- REGISTRAR PRODUCTO ---")

    codigo = input("Código: ").strip()
    nombre = input("Nombre: ").strip()
    categoria = input("Categoría: ").strip()

    if codigo == "" or nombre == "" or categoria == "":
        print("Todos los campos son obligatorios.")
        return

    try:
        precio = float(input("Precio: "))
    except ValueError:
        print("El precio debe ser un número.")
        return

    if precio <= 0:
        print("El precio debe ser mayor que cero.")
        return

    producto = Producto(
        codigo=codigo,
        nombre=nombre,
        categoria=categoria,
        precio=precio,
    )

    resultado = restaurante.registrar_producto(producto)
    print(resultado)


def registrar_bebida(restaurante: Restaurante) -> None:
    """
    Solicita los datos de una bebida.
    """

    print("\n--- REGISTRAR BEBIDA ---")

    codigo = input("Código: ").strip()
    nombre = input("Nombre: ").strip()
    categoria = input("Categoría: ").strip()

    if codigo == "" or nombre == "" or categoria == "":
        print("Todos los campos son obligatorios.")
        return

    try:
        precio = float(input("Precio: "))
    except ValueError:
        print("El precio debe ser un número.")
        return

    if precio <= 0:
        print("El precio debe ser mayor que cero.")
        return

    tamano = input("Tamaño: ").strip()

    if tamano == "":
        print("Todos los campos son obligatorios.")
        return

    bebida = Bebida(
        codigo=codigo,
        nombre=nombre,
        categoria=categoria,
        precio=precio,
        tamano=tamano,
    )

    resultado = restaurante.registrar_producto(bebida)
    print(resultado)


def registrar_cliente(restaurante: Restaurante) -> None:
    """
    Solicita los datos de un cliente.
    """

    print("\n--- REGISTRAR CLIENTE ---")

    identificacion = input("Identificación: ").strip()
    nombre = input("Nombre: ").strip()
    correo = input("Correo: ").strip()

    if identificacion == "" or nombre == "" or correo == "":
        print("Todos los campos son obligatorios.")
        return

    cliente = Cliente(
        identificacion=identificacion,
        nombre=nombre,
        correo=correo,
    )

    resultado = restaurante.registrar_cliente(cliente)
    print(resultado)


def mostrar_productos(restaurante: Restaurante) -> None:
    """
    Muestra todos los productos registrados.
    """

    productos = restaurante.listar_productos()

    if not productos:
        print("\nNo existen productos registrados.")
        return

    print("\n=== PRODUCTOS REGISTRADOS ===")

    for producto in productos:
        print(producto)


def mostrar_clientes(restaurante: Restaurante) -> None:
    """
    Muestra todos los clientes registrados.
    """

    clientes = restaurante.listar_clientes()

    if not clientes:
        print("\nNo existen clientes registrados.")
        return

    print("\n=== CLIENTES REGISTRADOS ===")

    for cliente in clientes:
        print(cliente)


def main() -> None:
    """
    Punto de entrada del sistema.
    """

    restaurante = Restaurante()

    while True:

        mostrar_menu()

        opcion = input("\nSeleccione una opción: ").strip()

        if opcion == "1":

            registrar_producto(restaurante)

        elif opcion == "2":

            registrar_bebida(restaurante)

        elif opcion == "3":

            registrar_cliente(restaurante)

        elif opcion == "4":

            mostrar_productos(restaurante)

        elif opcion == "5":

            mostrar_clientes(restaurante)

        elif opcion == "6":

            print("\nPrograma finalizado.")
            break

        else:

            print("\nSeleccione una opción válida.")


if __name__ == "__main__":
    main()