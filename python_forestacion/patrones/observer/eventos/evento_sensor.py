"""
Evento emitido por los sensores (temperatura, humedad) cuando hay una nueva lectura.
Este evento es parte del patrón Observer.
"""

from datetime import datetime
from enum import Enum


class TipoSensor(Enum):
    """Tipos de sensores disponibles."""
    TEMPERATURA = "TEMPERATURA"
    HUMEDAD = "HUMEDAD"


class EventoSensor:
    """
    Evento emitido por los sensores cuando hay una nueva lectura.

    Attributes:
        tipo_sensor: Tipo de sensor que emitió el evento
        valor: Valor leído por el sensor
        timestamp: Momento en que se generó el evento
    """

    def __init__(self, tipo_sensor: TipoSensor, valor: float):
        """
        Crea un nuevo evento de sensor.

        Args:
            tipo_sensor: Tipo de sensor que emitió el evento
            valor: Valor leído por el sensor
        """
        self.tipo_sensor = tipo_sensor
        self.valor = valor
        self.timestamp = datetime.now()

    def get_tipo_sensor(self) -> TipoSensor:
        """Retorna el tipo de sensor."""
        return self.tipo_sensor

    def get_valor(self) -> float:
        """Retorna el valor leído."""
        return self.valor

    def get_timestamp(self) -> datetime:
        """Retorna el timestamp del evento."""
        return self.timestamp

    def __str__(self) -> str:
        """Representación en string del evento."""
        return f"[{self.timestamp}] {self.tipo_sensor.value}: {self.valor:.1f}"
