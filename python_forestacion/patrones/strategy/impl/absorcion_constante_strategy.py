"""
Implementación concreta de Strategy.
Estrategia de absorción de agua constante.
Ideal para hortalizas (lechuga, zanahoria) que mantienen un ritmo de absorción uniforme.

REFACTORIZADO: Usa constantes centralizadas en lugar de números mágicos.
"""

from datetime import date
from typing import TYPE_CHECKING
from ..absorcion_agua_strategy import AbsorcionAguaStrategy
from ....constantes import ABSORCION_CONSTANTE_DEFAULT

if TYPE_CHECKING:
    from ....entidades.cultivos.cultivo import Cultivo


class AbsorcionConstanteStrategy(AbsorcionAguaStrategy):
    """
    Estrategia de absorción de agua constante.
    Usa constantes centralizadas para el valor por defecto.
    """

    def __init__(self, cantidad_constante: int = ABSORCION_CONSTANTE_DEFAULT):
        """
        Crea una nueva estrategia de absorción constante.

        Args:
            cantidad_constante: Litros de agua que se absorben siempre.
                              Por defecto usa ABSORCION_CONSTANTE_DEFAULT.
        """
        self.cantidad_constante = cantidad_constante

    def calcular_absorcion(self, fecha: date, temperatura: float,
                          humedad: float, cultivo: 'Cultivo') -> int:
        """
        Retorna la cantidad constante de agua absorbida.

        Args:
            fecha: Fecha actual
            temperatura: Temperatura actual (°C)
            humedad: Humedad actual (%)
            cultivo: El cultivo que absorbe agua

        Returns:
            Cantidad constante de agua absorbida
        """
        return self.cantidad_constante

    def get_nombre(self) -> str:
        """Retorna el nombre de la estrategia."""
        return f"Absorción Constante ({self.cantidad_constante}L)"
