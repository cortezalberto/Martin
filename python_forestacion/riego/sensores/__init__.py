"""
Sensores para el sistema de riego.
Incluye lecturas de temperatura y humedad.
"""

from .temperatura_reader_task import TemperaturaReaderTask
from .humedad_reader_task import HumedadReaderTask

__all__ = ['TemperaturaReaderTask', 'HumedadReaderTask']
