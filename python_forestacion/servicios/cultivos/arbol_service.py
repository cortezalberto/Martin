"""
Servicio para operaciones específicas de árboles.
Contiene la lógica de negocio de crecimiento y floración.

REFACTORIZADO: Hereda de CultivoService para compartir absorver_agua().
"""
from typing import TYPE_CHECKING

from python_forestacion.servicios.cultivos.cultivo_service import CultivoService

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.arbol import Arbol
    from python_forestacion.patrones.strategy.absorcion_agua_strategy import AbsorcionAguaStrategy


class ArbolService(CultivoService):
    """
    Servicio para operaciones específicas de árboles.
    REFACTORIZADO: Hereda de CultivoService para eliminar código duplicado.
    """

    def __init__(self, estrategia: 'AbsorcionAguaStrategy'):
        """
        Constructor que recibe la estrategia de absorción.

        Args:
            estrategia: Estrategia de absorción de agua a utilizar
        """
        super().__init__(estrategia)

    def crecer(self, arbol: 'Arbol', incremento: float) -> bool:
        """
        Hace crecer un árbol incrementando su altura.

        Args:
            arbol: El árbol a crecer
            incremento: El incremento de altura (debe ser >0 y <1)

        Returns:
            True si creció exitosamente, False si no
        """
        if 0 < incremento < 1:
            arbol.set_altura(arbol.get_altura() + incremento)
            # Consumir agua al crecer
            self._consumir_agua_por_crecimiento(arbol)
            return True
        return False

    def _consumir_agua_por_crecimiento(self, arbol: 'Arbol') -> None:
        """
        Consume agua del árbol por el proceso de crecimiento.
        Este método puede ser sobrescrito por servicios específicos.

        Args:
            arbol: El árbol que consume agua
        """
        if arbol.get_agua() > 0:
            arbol.set_agua(arbol.get_agua() - 1)
