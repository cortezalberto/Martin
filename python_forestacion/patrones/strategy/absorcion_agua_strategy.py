"""
PATRÓN DE DISEÑO: STRATEGY

Estrategia para calcular la absorción de agua de un cultivo.
Permite diferentes algoritmos de absorción según el tipo de cultivo,
condiciones ambientales y estación del año.

Este patrón permite definir una familia de algoritmos, encapsular cada uno,
y hacerlos intercambiables. Strategy permite que el algoritmo varíe
independientemente de los clientes que lo utilizan.
"""

from abc import ABC, abstractmethod
from datetime import date
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ...entidades.cultivos.cultivo import Cultivo


class AbsorcionAguaStrategy(ABC):
    """
    Estrategia para calcular la absorción de agua de un cultivo.
    """

    @abstractmethod
    def calcular_absorcion(self, fecha: date, temperatura: float,
                          humedad: float, cultivo: 'Cultivo') -> int:
        """
        Calcula la cantidad de agua (en litros) que el cultivo absorbe.

        Args:
            fecha: Fecha actual
            temperatura: Temperatura actual (°C)
            humedad: Humedad actual (%)
            cultivo: El cultivo que absorbe agua

        Returns:
            Cantidad de agua absorbida en litros
        """
        pass

    @abstractmethod
    def get_nombre(self) -> str:
        """
        Retorna el nombre descriptivo de la estrategia.

        Returns:
            Nombre de la estrategia
        """
        pass
