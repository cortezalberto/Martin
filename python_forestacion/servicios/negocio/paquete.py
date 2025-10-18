"""
Contenedor genérico tipo-seguro para cultivos cosechados.
Funciona como DTO (Data Transfer Object).
"""
from typing import List, Generic, TypeVar, TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.cultivo import Cultivo

# TypeVar para hacer la clase genérica
T = TypeVar('T', bound='Cultivo')


class Paquete(Generic[T]):
    """
    Contenedor genérico tipo-seguro para cultivos cosechados.

    Type Parameters:
        T: Tipo de cultivo que contiene el paquete
    """

    def __init__(self):
        """
        Constructor del paquete.
        REFACTORIZADO: Corregido type hint para _id usando Optional[int].
        """
        self._id: Optional[int] = None
        self._productos: List[T] = []

    def add_item(self, producto: T) -> None:
        """
        Agrega un producto al paquete.

        Args:
            producto: Cultivo a agregar
        """
        self._productos.append(producto)

    def get_items(self) -> List[T]:
        """
        Obtiene una vista inmutable de los productos.

        Returns:
            Lista de productos (no debe ser modificada)
        """
        # Python no tiene Collections.unmodifiableList(),
        # pero devolvemos una copia para seguridad
        return list(self._productos)

    def get_items_interno(self) -> List[T]:
        """
        Obtiene la lista mutable de productos (solo para uso interno de servicios).

        Returns:
            Lista mutable de productos
        """
        return self._productos

    def mostrar_contenido_paquete(self) -> None:
        """
        Muestra el contenido del paquete en consola.
        """
        print("CONTENIDO DEL PAQUETE")
        print("=====================")
        print(f"Cantidad de items: {len(self._productos)}")
        for i, c in enumerate(self._productos, start=1):
            print(f"Item {i}: {c.__class__.__name__}")
        print("=====================")

    def mostrar_contenido_caja(self) -> None:
        """
        Alias para compatibilidad con código existente.

        .. deprecated::
            Use :meth:`mostrar_contenido_paquete` en su lugar
        """
        self.mostrar_contenido_paquete()

    def get_id(self) -> int:
        """
        Obtiene el ID del paquete.

        Returns:
            ID del paquete
        """
        return self._id

    def set_id(self, id_paquete: int) -> None:
        """
        Establece el ID del paquete.

        Args:
            id_paquete: ID del paquete
        """
        self._id = id_paquete
