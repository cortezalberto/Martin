"""
Tarea de lectura de sensor de temperatura.
Simula lecturas periódicas de un sensor de temperatura.

REFACTORIZADO:
- Usa constantes centralizadas para rangos e intervalos
- PATRÓN OBSERVER: Hereda de Observable para notificar cambios de temperatura
"""

import threading
import time
import random

from python_forestacion.constantes import (
    SENSOR_TEMP_MIN,
    SENSOR_TEMP_MAX,
    INTERVALO_SENSOR_TEMPERATURA
)
from python_forestacion.patrones.observer.observable import Observable


class TemperaturaReaderTask(threading.Thread, Observable[float]):
    """
    Tarea que lee periódicamente el sensor de temperatura.
    Implementa Runnable usando threading.Thread.
    PATRÓN OBSERVER: Hereda de Observable para notificar cambios a los observadores.
    """

    def __init__(self):
        """Inicializa la tarea de lectura de temperatura."""
        threading.Thread.__init__(self)
        Observable.__init__(self)
        self._ultima_temperatura = float('nan')
        self._ejecutando = threading.Event()
        self._ejecutando.set()  # Inicialmente en ejecución
        self.daemon = True

    def run(self) -> None:
        """
        Ejecuta el bucle de lectura de temperatura.
        Lee el sensor cada INTERVALO_SENSOR_TEMPERATURA segundos mientras esté activo.
        PATRÓN OBSERVER: Notifica a los observadores cuando hay una nueva lectura.
        """
        while self._ejecutando.is_set():
            try:
                self._ultima_temperatura = self._leer_sensor()
                print(f"[Temperatura] {self._ultima_temperatura:.2f} °C")

                # PATRÓN OBSERVER: Notificar cambio a todos los observadores
                self.notificar_observadores(self._ultima_temperatura)

                time.sleep(INTERVALO_SENSOR_TEMPERATURA)
            except InterruptedError:
                break

    def _leer_sensor(self) -> float:
        """
        Simula la lectura del sensor de temperatura.

        Returns:
            Temperatura entre SENSOR_TEMP_MIN y SENSOR_TEMP_MAX °C
        """
        rango = SENSOR_TEMP_MAX - SENSOR_TEMP_MIN
        return SENSOR_TEMP_MIN + random.random() * rango

    def get_ultima_temperatura(self) -> float:
        """
        Obtiene la última temperatura leída.

        Returns:
            Última temperatura en °C (NaN si no hay lectura aún)
        """
        return self._ultima_temperatura

    def detener(self) -> None:
        """
        Detiene la tarea de lectura de temperatura.
        """
        self._ejecutando.clear()
