from abc import ABC
from python_forestacion.entidades.cultivos.cultivo import Cultivo


class Hortaliza(Cultivo, ABC):
    """
    Entidad que representa una hortaliza.
    Contiene solo el estado (datos) de la hortaliza.
    La lógica de comportamiento está en HortalizaService.
    """

    def __init__(self, agua: int, superficie: float, invernadero: bool):
        """
        Constructor de Hortaliza.
        REFACTORIZADO: Parámetros con nombres completos (no abreviados).

        Args:
            agua: Cantidad de agua en litros
            superficie: Superficie ocupada en m²
            invernadero: Si requiere invernadero
        """
        self._agua = agua
        self._superficie = superficie
        self._requiere_invernadero = invernadero

    # Getters y Setters
    def get_agua(self) -> int:
        return self._agua

    def set_agua(self, agua: int) -> None:
        """
        Establece la cantidad de agua de la hortaliza.
        REFACTORIZADO: Añadida validación para evitar valores negativos.

        Args:
            agua: Cantidad de agua en litros

        Raises:
            ValueError: Si el agua es negativa
        """
        if agua < 0:
            raise ValueError(f"El agua no puede ser negativa: {agua}L")
        self._agua = agua

    def get_superficie(self) -> float:
        return self._superficie

    def set_superficie(self, superficie: float) -> None:
        """
        Establece la superficie ocupada por la hortaliza.
        REFACTORIZADO: Añadida validación para evitar valores negativos o cero.

        Args:
            superficie: Superficie en m²

        Raises:
            ValueError: Si la superficie es negativa o cero
        """
        if superficie <= 0:
            raise ValueError(f"La superficie debe ser mayor a cero: {superficie}m²")
        self._superficie = superficie

    def get_requiere_invernadero(self) -> bool:
        return self._requiere_invernadero
