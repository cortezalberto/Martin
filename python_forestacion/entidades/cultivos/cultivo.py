from abc import ABC, abstractmethod


class Cultivo(ABC):
    """
    Entidad base para todos los cultivos.
    Representa el estado común de cualquier cultivo plantado.
    La lógica de negocio está en CultivoService.
    """

    EDAD_MAXIMA = 20

    @abstractmethod
    def get_superficie(self) -> float:
        """Obtiene la superficie ocupada por el cultivo en m²"""
        pass

    @abstractmethod
    def get_agua(self) -> int:
        """Obtiene la cantidad de agua del cultivo en litros"""
        pass

    @abstractmethod
    def set_agua(self, agua: int) -> None:
        """Establece la cantidad de agua del cultivo en litros"""
        pass
