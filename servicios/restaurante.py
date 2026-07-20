from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    """
    Servicio encargado de administrar productos y clientes.

    Principio SRP:
    Esta clase únicamente administra las colecciones
    del restaurante.
    """

    def __init__(self) -> None:

        self._productos: list[Producto] = []
        self._clientes: list[Cliente] = []

    def registrar_producto(
        self,
        producto: Producto,
    ) -> str:
        """
        Registra un producto si el código no existe.
        """

        if self._buscar_producto(producto.codigo) is not None:
            return (
                f"Ya existe un producto con el código "
                f"{producto.codigo}."
            )

        self._productos.append(producto)

        return (
            f'El producto "{producto.nombre}" fue registrado.'
        )

    def registrar_cliente(
        self,
        cliente: Cliente,
    ) -> str:
        """
        Registra un cliente si su identificación
        no existe.
        """

        if (
            self._buscar_cliente(
                cliente.identificacion
            )
            is not None
        ):
            return (
                "Ya existe un cliente con la identificación "
                f"{cliente.identificacion}."
            )

        self._clientes.append(cliente)

        return (
            f'El cliente "{cliente.nombre}" fue registrado.'
        )

    def listar_productos(self) -> list[str]:
        """
        Devuelve la información de todos
        los productos.

        Polimorfismo:
        Producto y Bebida responden al mismo método
        mostrar_informacion().
        """

        return [
            producto.mostrar_informacion()
            for producto in self._productos
        ]

    def listar_clientes(self) -> list[str]:
        """
        Devuelve la información
        de todos los clientes.
        """

        return [
            cliente.mostrar_informacion()
            for cliente in self._clientes
        ]

    def _buscar_producto(
        self,
        codigo: str,
    ) -> Producto | None:
        """
        Busca un producto por código.
        """

        for producto in self._productos:

            if producto.codigo == codigo:
                return producto

        return None

    def _buscar_cliente(
        self,
        identificacion: str,
    ) -> Cliente | None:
        """
        Busca un cliente por identificación.
        """

        for cliente in self._clientes:

            if (
                cliente.identificacion
                == identificacion
            ):
                return cliente

        return None