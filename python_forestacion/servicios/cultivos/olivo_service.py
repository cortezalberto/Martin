"""
Servicio para operaciones específicas del Olivo.
Implementa la lógica de negocio estacional del olivo.

REFACTORIZADO: Usa Strategy Pattern para absorción de agua.
REFACTORIZADO: Hereda de CultivoService (vía ArbolService) para eliminar duplicación.
"""
from datetime import datetime
from typing import TYPE_CHECKING

from python_forestacion.servicios.cultivos.arbol_service import ArbolService
from python_forestacion.patrones.strategy.impl.absorcion_seasonal_strategy import AbsorcionSeasonalStrategy
from python_forestacion.constantes import (
    MES_INICIO_COSECHA_OLIVO,
    MES_FIN_COSECHA_OLIVO,
    MES_INICIO_FLORACION_OLIVO,
    MES_FIN_FLORACION_OLIVO,
    MESES_CRECIMIENTO_ACTIVO,
    MESES_BAJO_CRECIMIENTO,
    CONSUMO_AGUA_CRECIMIENTO_ACTIVO,
    CONSUMO_AGUA_BAJO_CRECIMIENTO,
    INCREMENTO_ALTURA_OLIVO
)

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.olivo import Olivo


class OlivoService(ArbolService):
    """
    Servicio para operaciones específicas del Olivo.
    PATRÓN STRATEGY: Usa AbsorcionSeasonalStrategy para lógica de absorción.
    REFACTORIZADO: Hereda absorver_agua() de CultivoService, usa constantes.
    """

    def __init__(self):
        """Constructor que inyecta la estrategia de absorción."""
        # PATRÓN STRATEGY: Inyección de dependencia a clase base
        super().__init__(AbsorcionSeasonalStrategy())

    def cosechar(self, olivo: 'Olivo') -> bool:
        """
        Cosecha el olivo si está en temporada.
        REFACTORIZADO: Usa constantes en lugar de magic numbers.

        Args:
            olivo: El olivo a cosechar

        Returns:
            True si se pudo cosechar, False si no es temporada
        """
        mes = datetime.now().month
        if MES_INICIO_COSECHA_OLIVO <= mes <= MES_FIN_COSECHA_OLIVO:
            print("Se ha cosechado este olivo")
            return True
        return False

    def florecer(self, olivo: 'Olivo') -> bool:
        """
        Determina si el olivo puede florecer según la estación.
        REFACTORIZADO: Usa constantes en lugar de magic numbers.

        Args:
            olivo: El olivo

        Returns:
            True si puede florecer (septiembre a diciembre), False en caso contrario
        """
        mes = datetime.now().month
        return MES_INICIO_FLORACION_OLIVO <= mes <= MES_FIN_FLORACION_OLIVO

    def consumir_agua(self, olivo: 'Olivo') -> int:
        """
        Consume agua y crece según la estación del año.
        REFACTORIZADO: Usa constantes en lugar de magic numbers y listas hardcodeadas.

        Args:
            olivo: El olivo que consume agua

        Returns:
            Cantidad de agua consumida
        """
        mes = datetime.now().month

        # Temporada de crecimiento activo (otoño, invierno, primavera)
        if mes in MESES_CRECIMIENTO_ACTIVO:
            agua_consumida = CONSUMO_AGUA_CRECIMIENTO_ACTIVO
            self.crecer(olivo, INCREMENTO_ALTURA_OLIVO)
        # Temporada de bajo crecimiento (verano)
        elif mes in MESES_BAJO_CRECIMIENTO:
            agua_consumida = CONSUMO_AGUA_BAJO_CRECIMIENTO
        else:
            agua_consumida = 0

        # Actualizar agua del olivo
        olivo.set_agua(olivo.get_agua() - agua_consumida)
        return agua_consumida

    def mostrar_datos(self, olivo: 'Olivo') -> None:
        """
        Muestra los datos específicos del olivo.

        Args:
            olivo: El olivo a mostrar
        """
        print(f"Cultivo {olivo.__class__.__name__}")
        print(f"Fruto: {olivo.get_fruto().name}")
        print(f"Altura: {olivo.get_altura()}")
