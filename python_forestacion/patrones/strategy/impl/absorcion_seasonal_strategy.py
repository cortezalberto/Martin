"""
Implementación concreta de Strategy.
Estrategia de absorción de agua que varía según la estación del año.
Ideal para árboles (pino, olivo) que tienen ciclos de crecimiento seasonal.

REFACTORIZADO: Usa constantes centralizadas en lugar de números mágicos.
"""

from datetime import date
from typing import TYPE_CHECKING
from ..absorcion_agua_strategy import AbsorcionAguaStrategy
from ....constantes import (
    ABSORCION_SEASONAL_VERANO,
    ABSORCION_SEASONAL_INVIERNO,
    MES_INICIO_VERANO,
    MES_FIN_VERANO
)

if TYPE_CHECKING:
    from ....entidades.cultivos.cultivo import Cultivo


class AbsorcionSeasonalStrategy(AbsorcionAguaStrategy):
    """
    Estrategia de absorción de agua que varía según la estación del año.
    Usa constantes centralizadas para los valores de absorción.
    """

    def calcular_absorcion(self, fecha: date, temperatura: float,
                          humedad: float, cultivo: 'Cultivo') -> int:
        """
        Calcula la absorción de agua según la estación usando constantes.

        Args:
            fecha: Fecha actual
            temperatura: Temperatura actual (°C)
            humedad: Humedad actual (%)
            cultivo: El cultivo que absorbe agua

        Returns:
            Cantidad de agua absorbida en litros
        """
        mes = fecha.month

        # Primavera y verano: mayor absorción
        if MES_INICIO_VERANO <= mes <= MES_FIN_VERANO:
            return ABSORCION_SEASONAL_VERANO
        # Otoño e invierno: menor absorción
        else:
            return ABSORCION_SEASONAL_INVIERNO

    def get_nombre(self) -> str:
        """Retorna el nombre de la estrategia."""
        return "Absorción Seasonal"
