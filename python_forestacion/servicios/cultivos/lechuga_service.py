"""
Servicio para operaciones específicas de la Lechuga.

REFACTORIZADO: Usa Strategy Pattern para absorción de agua.
REFACTORIZADO: Hereda de CultivoService para eliminar duplicación.
"""
from typing import TYPE_CHECKING

from python_forestacion.servicios.cultivos.cultivo_service import CultivoService
from python_forestacion.patrones.strategy.impl.absorcion_constante_strategy import AbsorcionConstanteStrategy
from python_forestacion.constantes import CONSUMO_AGUA_HORTALIZA

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.lechuga import Lechuga


class LechugaService(CultivoService):
    """
    Servicio para operaciones específicas de la Lechuga.
    PATRÓN STRATEGY: Usa AbsorcionConstanteStrategy para lógica de absorción.
    REFACTORIZADO: Hereda absorver_agua() de CultivoService.
    """

    def __init__(self):
        """Constructor que inyecta la estrategia de absorción."""
        # PATRÓN STRATEGY: Inyección de dependencia a clase base
        # Lechuga absorbe 1L constantemente
        super().__init__(AbsorcionConstanteStrategy(cantidad_constante=1))

    def desarrollar_semilla(self, lechuga: 'Lechuga') -> None:
        """
        Desarrolla la semilla de la lechuga.

        Args:
            lechuga: La lechuga
        """
        print("Desarrollando semilla de lechuga")

    def consumir_agua(self, lechuga: 'Lechuga') -> int:
        """
        Consume agua (constante durante todo el año).
        REFACTORIZADO: Usa constante y actualiza agua correctamente.

        Args:
            lechuga: La lechuga que consume agua

        Returns:
            Cantidad de agua consumida
        """
        agua_consumida = CONSUMO_AGUA_HORTALIZA
        lechuga.set_agua(lechuga.get_agua() - agua_consumida)
        return agua_consumida

    def mostrar_datos(self, lechuga: 'Lechuga') -> None:
        """
        Muestra los datos específicos de la lechuga.

        Args:
            lechuga: La lechuga a mostrar
        """
        print(f"Cultivo: {lechuga.__class__.__name__}")
        print(f"Variedad: {lechuga.get_variedad()}")
