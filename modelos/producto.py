class Producto:
    """
    Clase que representa un producto del restaurante.

    Principio OCP:
    Esta clase puede ampliarse mediante clases hijas,
    como Bebida, sin modificar su funcionamiento.
    """

    def __init__(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float,
    ) -> None:

        self._codigo = codigo
        self._nombre = nombre
        self._categoria = categoria
        self._precio = precio

    @property
    def codigo(self) -> str:
        return self._codigo

    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def categoria(self) -> str:
        return self._categoria

    @property
    def precio(self) -> float:
        return self._precio

    def mostrar_informacion(self) -> str:
        """
        Devuelve la información del producto.
        """

        return (
            f"[Producto] "
            f"Código: {self.codigo} | "
            f"Nombre: {self.nombre} | "
            f"Categoría: {self.categoria} | "
            f"Precio: ${self.precio:.2f}"
        )