"""
Tarea de lectura de sensor de humedad.
Simula lecturas periódicas de un sensor de humedad.

REFACTORIZADO:
- Usa constantes centralizadas para rangos e intervalos
- PATRÓN OBSERVER: Hereda de Observable para notificar cambios de humedad
"""

import threading
import time
import random

from python_forestacion.constantes import (
    SENSOR_HUMEDAD_MIN,
    SENSOR_HUMEDAD_MAX,
    INTERVALO_SENSOR_HUMEDAD
)
from python_forestacion.patrones.observer.observable import Observable


class HumedadReaderTask(threading.Thread, Observable[float]):
    """
    Tarea que lee periódicamente el sensor de humedad.
    Implementa Runnable usando threading.Thread.
    PATRÓN OBSERVER: Hereda de Observable para notificar cambios a los observadores.
    """

    def __init__(self):
        """Inicializa la tarea de lectura de humedad."""
        threading.Thread.__init__(self)
        Observable.__init__(self)
        self._ultima_humedad = float('nan')
        self._ejecutando = threading.Event()
        self._ejecutando.set()  # Inicialmente en ejecución
        self.daemon = True

    def run(self) -> None:
        """
        Ejecuta el bucle de lectura de humedad.
        Lee el sensor cada INTERVALO_SENSOR_HUMEDAD segundos mientras esté activo.
        PATRÓN OBSERVER: Notifica a los observadores cuando hay una nueva lectura.
        """
        while self._ejecutando.is_set():
            try:
                self._ultima_humedad = self._leer_sensor()
                print(f"[Humedad] {self._ultima_humedad:.2f} % ")

                # PATRÓN OBSERVER: Notificar cambio a todos los observadores
                self.notificar_observadores(self._ultima_humedad)

                time.sleep(INTERVALO_SENSOR_HUMEDAD)
            except InterruptedError:
                break

    def _leer_sensor(self) -> float:
        """
        Simula la lectura del sensor de humedad.

        Returns:
            Humedad entre SENSOR_HUMEDAD_MIN% y SENSOR_HUMEDAD_MAX%
        """
        rango = SENSOR_HUMEDAD_MAX - SENSOR_HUMEDAD_MIN
        return SENSOR_HUMEDAD_MIN + random.random() * rango

    def get_ultima_humedad(self) -> float:
        """
        Obtiene la última humedad leída.

        Returns:
            Última humedad en % (NaN si no hay lectura aún)
        """
        return self._ultima_humedad

    def detener(self) -> None:
        """
        Detiene la tarea de lectura de humedad.
        """
        self._ejecutando.clear()
