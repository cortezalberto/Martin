"""
Servicio base para operaciones comunes de cultivos.
Contiene la lógica de negocio relacionada con cultivos.

REFACTORIZADO: Añadido método común absorver_agua() para eliminar duplicación.
"""
# Standard library
from abc import ABC
from datetime import datetime
from typing import TYPE_CHECKING

# Local application
from python_forestacion.constantes import TEMPERATURA_DEFAULT, HUMEDAD_DEFAULT

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.cultivo import Cultivo
    from python_forestacion.patrones.strategy.absorcion_agua_strategy import AbsorcionAguaStrategy


class CultivoService(ABC):
    """
    Servicio base para operaciones comunes de cultivos.
    Define el método común absorver_agua() que todos los servicios comparten.
    """

    def __init__(self, estrategia: 'AbsorcionAguaStrategy'):
        """
        Constructor que recibe la estrategia de absorción.

        Args:
            estrategia: Estrategia de absorción de agua a utilizar
        """
        self._estrategia_absorcion = estrategia

    def absorver_agua(self, cultivo: 'Cultivo') -> int:
        """
        Absorbe agua usando la estrategia de absorción inyectada.
        PATRÓN STRATEGY: Delega el cálculo a la estrategia.
        REFACTORIZADO: Método común para todos los servicios de cultivos.

        Args:
            cultivo: El cultivo que absorbe agua

        Returns:
            Cantidad de agua absorbida en litros
        """
        # Obtener contexto ambiental (fecha, temperatura, humedad)
        fecha = datetime.now().date()
        temperatura = TEMPERATURA_DEFAULT  # Usando constante
        humedad = HUMEDAD_DEFAULT  # Usando constante

        # PATRÓN STRATEGY: Delegar cálculo a la estrategia
        agua_absorvida = self._estrategia_absorcion.calcular_absorcion(
            fecha, temperatura, humedad, cultivo
        )

        # Actualizar agua del cultivo
        cultivo.set_agua(cultivo.get_agua() + agua_absorvida)
        return agua_absorvida

    def mostrar_datos(self, cultivo: 'Cultivo') -> None:
        """
        Muestra los datos de un cultivo en consola.

        Args:
            cultivo: El cultivo a mostrar
        """
        print(f"Cultivo: {cultivo.__class__.__name__}")
        print(f"Superficie: {cultivo.get_superficie()} m²")
        print(f"Agua almacenada: {cultivo.get_agua()} L")
