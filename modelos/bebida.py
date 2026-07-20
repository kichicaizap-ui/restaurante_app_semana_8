from modelos.producto import Producto


class Bebida(Producto):
    """
    Representa una bebida del restaurante.

    Principio OCP:
    Esta clase amplía el sistema sin modificar
    la clase Producto.
    """

    def __init__(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float,
        tamano: str,
    ) -> None:

        super().__init__(
            codigo,
            nombre,
            categoria,
            precio,
        )

        self._tamano = tamano

    @property
    def tamano(self) -> str:
        """Devuelve el tamaño de la bebida."""
        return self._tamano

    def mostrar_informacion(self) -> str:
        """
        Devuelve la información específica
        de una bebida.
        """

        return (
            f"[Bebida] "
            f"Código: {self.codigo} | "
            f"Nombre: {self.nombre} | "
            f"Categoría: {self.categoria} | "
            f"Precio: ${self.precio:.2f} | "
            f"Tamaño: {self.tamano}"
        )