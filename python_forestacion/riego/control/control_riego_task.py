"""
Tarea de control de riego automatizado.
Monitorea sensores de temperatura y humedad para decidir cuándo regar.

REFACTORIZADO: Usa inyección de dependencias y constantes centralizadas.
MEJORAS: Usa constantes UPPER_CASE para condiciones de riego e intervalos.
"""

import threading
import time
import math
import sys
from typing import TYPE_CHECKING

from python_forestacion.constantes import (
    TEMP_MIN_RIEGO,
    TEMP_MAX_RIEGO,
    HUMEDAD_MAX_RIEGO,
    INTERVALO_CONTROL_RIEGO
)

if TYPE_CHECKING:
    from ...entidades.terrenos.plantacion import Plantacion
    from ...servicios.terrenos.plantacion_service import PlantacionService
    from ..sensores.temperatura_reader_task import TemperaturaReaderTask
    from ..sensores.humedad_reader_task import HumedadReaderTask


class ControlRiegoTask(threading.Thread):
    """
    Tarea de control de riego automatizado.
    Monitorea sensores y controla el riego de la plantación.
    """

    def __init__(self, temp_task: 'TemperaturaReaderTask',
                 hum_task: 'HumedadReaderTask',
                 finca: 'Plantacion',
                 plantacion_service: 'PlantacionService'):
        """
        Constructor con inyección de dependencias.

        Args:
            temp_task: Tarea de lectura de temperatura
            hum_task: Tarea de lectura de humedad
            finca: Plantación a regar
            plantacion_service: Servicio de plantación (inyectado)
        """
        super().__init__()
        self.temp_task = temp_task
        self.hum_task = hum_task
        self.finca = finca
        self.plantacion_service = plantacion_service
        self._ejecutando = threading.Event()
        self._ejecutando.set()  # Inicialmente en ejecución
        self.daemon = True

    def run(self) -> None:
        """
        Ejecuta el bucle de control de riego.
        Monitorea sensores y riega cuando las condiciones son apropiadas.

        Condiciones de riego:
        - Temperatura: TEMP_MIN_RIEGO °C ≤ temp ≤ TEMP_MAX_RIEGO °C
        - Humedad: < HUMEDAD_MAX_RIEGO %
        - Agua disponible: > AGUA_MINIMA L
        """
        while self._ejecutando.is_set():
            try:
                temp = self.temp_task.get_ultima_temperatura()
                hum = self.hum_task.get_ultima_humedad()

                # Verificar que tenemos lecturas válidas
                if not math.isnan(temp) and not math.isnan(hum):
                    # Condiciones de riego usando constantes centralizadas
                    if TEMP_MIN_RIEGO <= temp <= TEMP_MAX_RIEGO and hum < HUMEDAD_MAX_RIEGO:
                        self.plantacion_service.regar(self.finca)

                time.sleep(INTERVALO_CONTROL_RIEGO)

            except Exception as e:
                # Importación local para evitar ciclos
                from ...excepciones.agua_agotada_exception import AguaAgotadaException

                if isinstance(e, AguaAgotadaException):
                    # Agua agotada: detener riego y notificar
                    print(e.get_full_message(), file=sys.stderr)
                    print("Sistema de riego detenido automáticamente por falta de agua.",
                          file=sys.stderr)
                    self._ejecutando.clear()
                    break
                else:
                    # Otra excepción
                    break

    def detener(self) -> None:
        """
        Detiene la tarea de control de riego.
        """
        self._ejecutando.clear()
