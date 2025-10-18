"""
Evento emitido por la plantación cuando hay cambios importantes en su estado.
Este evento es parte del patrón Observer.
"""

from datetime import datetime
from enum import Enum
from typing import Optional


class TipoEventoPlantacion(Enum):
    """Tipos de eventos de plantación."""
    CULTIVO_PLANTADO = "CULTIVO_PLANTADO"
    CULTIVO_COSECHADO = "CULTIVO_COSECHADO"
    AGUA_AGREGADA = "AGUA_AGREGADA"
    AGUA_CONSUMIDA = "AGUA_CONSUMIDA"
    AGUA_BAJA = "AGUA_BAJA"
    AGUA_CRITICA = "AGUA_CRITICA"


class EventoPlantacion:
    """
    Evento emitido por la plantación cuando hay cambios importantes en su estado.

    Attributes:
        tipo: Tipo de evento de plantación
        agua_disponible: Cantidad de agua disponible en la plantación
        cultivo: Cultivo relacionado con el evento (puede ser None)
        timestamp: Momento en que se generó el evento
        detalles: Detalles adicionales del evento
    """

    def __init__(self, tipo: TipoEventoPlantacion, agua_disponible: float,
                 cultivo: Optional[object], detalles: str):
        """
        Crea un nuevo evento de plantación.

        Args:
            tipo: Tipo de evento de plantación
            agua_disponible: Cantidad de agua disponible
            cultivo: Cultivo relacionado (puede ser None)
            detalles: Detalles adicionales del evento
        """
        self.tipo = tipo
        self.agua_disponible = agua_disponible
        self.cultivo = cultivo
        self.timestamp = datetime.now()
        self.detalles = detalles

    def get_tipo(self) -> TipoEventoPlantacion:
        """Retorna el tipo de evento."""
        return self.tipo

    def get_agua_disponible(self) -> float:
        """Retorna el agua disponible."""
        return self.agua_disponible

    def get_cultivo(self) -> Optional[object]:
        """Retorna el cultivo relacionado."""
        return self.cultivo

    def get_timestamp(self) -> datetime:
        """Retorna el timestamp del evento."""
        return self.timestamp

    def get_detalles(self) -> str:
        """Retorna los detalles del evento."""
        return self.detalles

    def __str__(self) -> str:
        """Representación en string del evento."""
        return (f"[{self.timestamp}] {self.tipo.value} - "
                f"Agua: {self.agua_disponible:.1f}L - {self.detalles}")
