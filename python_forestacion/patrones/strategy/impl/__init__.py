"""
Implementaciones concretas de estrategias.
"""

from .absorcion_seasonal_strategy import AbsorcionSeasonalStrategy
from .absorcion_constante_strategy import AbsorcionConstanteStrategy

__all__ = ['AbsorcionSeasonalStrategy', 'AbsorcionConstanteStrategy']
