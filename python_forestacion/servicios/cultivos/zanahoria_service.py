"""
Servicio para operaciones específicas de la Zanahoria.

REFACTORIZADO: Usa Strategy Pattern para absorción de agua.
REFACTORIZADO: Hereda de CultivoService para eliminar duplicación.
"""
from typing import TYPE_CHECKING

from python_forestacion.servicios.cultivos.cultivo_service import CultivoService
from python_forestacion.patrones.strategy.impl.absorcion_constante_strategy import AbsorcionConstanteStrategy
from python_forestacion.constantes import CONSUMO_AGUA_HORTALIZA

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.zanahoria import Zanahoria


class ZanahoriaService(CultivoService):
    """
    Servicio para operaciones específicas de la Zanahoria.
    PATRÓN STRATEGY: Usa AbsorcionConstanteStrategy para lógica de absorción.
    REFACTORIZADO: Hereda absorver_agua() de CultivoService.
    """

    def __init__(self):
        """Constructor que inyecta la estrategia de absorción."""
        # PATRÓN STRATEGY: Inyección de dependencia a clase base
        # Zanahoria absorbe 2L constantemente
        super().__init__(AbsorcionConstanteStrategy(cantidad_constante=2))

    def desarrollar_semilla(self, zanahoria: 'Zanahoria') -> None:
        """
        Desarrolla la semilla de la zanahoria.

        Args:
            zanahoria: La zanahoria
        """
        print("Desarrollando semilla de zanahoria")

    def consumir_agua(self, zanahoria: 'Zanahoria') -> int:
        """
        Consume agua (constante durante todo el año).
        REFACTORIZADO: Usa constante y actualiza agua correctamente.

        Args:
            zanahoria: La zanahoria que consume agua

        Returns:
            Cantidad de agua consumida
        """
        agua_consumida = CONSUMO_AGUA_HORTALIZA
        zanahoria.set_agua(zanahoria.get_agua() - agua_consumida)
        return agua_consumida

    def mostrar_datos(self, zanahoria: 'Zanahoria') -> None:
        """
        Muestra los datos específicos de la zanahoria.

        Args:
            zanahoria: La zanahoria a mostrar
        """
        print(f"Cultivo: {zanahoria.__class__.__name__}")
        if zanahoria.is_baby_carrot():
            print("Es baby carrot")
