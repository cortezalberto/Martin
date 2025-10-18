from typing import List
from python_forestacion.entidades.cultivos.cultivo import Cultivo
from python_forestacion.entidades.personal.trabajador import Trabajador


class Plantacion:
    """
    Entidad que representa una plantación o finca.
    Contiene solo el estado (datos) de la plantación.
    La lógica de plantar, regar, etc. está en PlantacionService.
    """

    def __init__(self, id_plantacion: int, nombre: str, agua: int, tierra: 'Tierra'):
        self._id = id_plantacion
        self._nombre = nombre
        self._agua_disponible = agua
        self._situada_en = tierra
        self._cultivos: List[Cultivo] = []
        self._trabajadores: List[Trabajador] = []

    # Getters y Setters
    def get_id(self) -> int:
        return self._id

    def set_id(self, id_plantacion: int) -> None:
        self._id = id_plantacion

    def get_nombre(self) -> str:
        return self._nombre

    def set_nombre(self, nombre: str) -> None:
        self._nombre = nombre

    def get_agua_disponible(self) -> int:
        return self._agua_disponible

    def set_agua_disponible(self, agua_disponible: int) -> None:
        """
        Establece el agua disponible en la plantación.
        REFACTORIZADO: Añadida validación para evitar valores negativos.

        Args:
            agua_disponible: Cantidad de agua en litros

        Raises:
            ValueError: Si el agua es negativa
        """
        if agua_disponible < 0:
            raise ValueError(f"El agua disponible no puede ser negativa: {agua_disponible}L")
        self._agua_disponible = agua_disponible

    def get_situada_en(self) -> 'Tierra':
        return self._situada_en

    def set_situada_en(self, situada_en: 'Tierra') -> None:
        self._situada_en = situada_en

    def get_cultivos(self) -> List[Cultivo]:
        """
        Retorna una copia de la lista de cultivos (vista inmutable).
        REFACTORIZADO: Protege el estado interno devolviendo una copia.

        Returns:
            Copia de la lista de cultivos
        """
        return self._cultivos.copy()

    def set_cultivos(self, cultivos: List[Cultivo]) -> None:
        """Establece la lista de cultivos (copia defensiva)"""
        self._cultivos = cultivos.copy()

    def get_trabajadores(self) -> List[Trabajador]:
        """
        Retorna una copia de la lista de trabajadores (vista inmutable).
        REFACTORIZADO: Protege el estado interno devolviendo una copia.

        Returns:
            Copia de la lista de trabajadores
        """
        return self._trabajadores.copy()

    def set_trabajadores(self, trabajadores: List[Trabajador]) -> None:
        """Establece la lista de trabajadores (copia defensiva)"""
        self._trabajadores = trabajadores.copy()

    def get_cultivos_interno(self) -> List[Cultivo]:
        """
        Acceso interno para servicios que necesitan modificar cultivos directamente.
        Público para uso de servicios, pero documentado como uso interno.

        Returns:
            Lista mutable de cultivos (para uso interno de servicios)
        """
        return self._cultivos

    def get_trabajadores_interno(self) -> List[Trabajador]:
        """
        Acceso interno para servicios que necesitan modificar trabajadores directamente.
        Público para uso de servicios, pero documentado como uso interno.

        Returns:
            Lista mutable de trabajadores (para uso interno de servicios)
        """
        return self._trabajadores
