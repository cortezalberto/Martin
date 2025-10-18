"""
Eventos para el patrón Observer.
Define los tipos de eventos que pueden ser emitidos por observables.
"""

from .evento_sensor import EventoSensor, TipoSensor
from .evento_plantacion import EventoPlantacion, TipoEventoPlantacion

__all__ = ['EventoSensor', 'TipoSensor', 'EventoPlantacion', 'TipoEventoPlantacion']
