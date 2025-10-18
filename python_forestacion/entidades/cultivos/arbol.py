from abc import ABC
from threading import Lock
from python_forestacion.entidades.cultivos.cultivo import Cultivo


class Arbol(Cultivo, ABC):
    """
    Entidad que representa un árbol.
    Contiene solo el estado (datos) del árbol.
    La lógica de comportamiento está en ArbolService.
    """

    # Contador estático thread-safe para IDs únicos
    _cant_arboles = 0
    _lock = Lock()

    def __init__(self, agua: int, altura: float, superficie: float):
        """
        Constructor de Arbol.
        REFACTORIZADO: Parámetros con nombres completos (no abreviados).

        Args:
            agua: Cantidad de agua en litros
            altura: Altura del árbol en metros
            superficie: Superficie ocupada en m²
        """
        with Arbol._lock:
            Arbol._cant_arboles += 1
            self._id = Arbol._cant_arboles

        self._agua = agua
        self._altura = altura
        self._superficie = superficie

    # Getters y Setters
    def get_id(self) -> int:
        return self._id

    def get_agua(self) -> int:
        return self._agua

    def set_agua(self, agua: int) -> None:
        """
        Establece la cantidad de agua del árbol.
        REFACTORIZADO: Añadida validación para evitar valores negativos.

        Args:
            agua: Cantidad de agua en litros

        Raises:
            ValueError: Si el agua es negativa
        """
        if agua < 0:
            raise ValueError(f"El agua no puede ser negativa: {agua}L")
        self._agua = agua

    def get_altura(self) -> float:
        return self._altura

    def set_altura(self, altura: float) -> None:
        """
        Establece la altura del árbol.
        REFACTORIZADO: Añadida validación para evitar valores negativos.

        Args:
            altura: Altura en metros

        Raises:
            ValueError: Si la altura es negativa
        """
        if altura < 0:
            raise ValueError(f"La altura no puede ser negativa: {altura}m")
        self._altura = altura

    def get_superficie(self) -> float:
        return self._superficie

    def set_superficie(self, superficie: float) -> None:
        """
        Establece la superficie ocupada por el árbol.
        REFACTORIZADO: Añadida validación para evitar valores negativos o cero.

        Args:
            superficie: Superficie en m²

        Raises:
            ValueError: Si la superficie es negativa o cero
        """
        if superficie <= 0:
            raise ValueError(f"La superficie debe ser mayor a cero: {superficie}m²")
        self._superficie = superficie

    @staticmethod
    def get_cant_arboles() -> int:
        return Arbol._cant_arboles
