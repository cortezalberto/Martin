"""
Servicio para operaciones específicas del Pino.
Implementa la lógica de negocio estacional del pino.

REFACTORIZADO: Usa Strategy Pattern para absorción de agua.
REFACTORIZADO: Hereda de CultivoService (vía ArbolService) para eliminar duplicación.
"""
from datetime import datetime
from typing import TYPE_CHECKING

from python_forestacion.servicios.cultivos.arbol_service import ArbolService
from python_forestacion.patrones.strategy.impl.absorcion_seasonal_strategy import AbsorcionSeasonalStrategy
from python_forestacion.constantes import (
    MES_INICIO_FLORACION_PINO,
    MES_FIN_FLORACION_PINO,
    MESES_CRECIMIENTO_ACTIVO,
    MESES_BAJO_CRECIMIENTO,
    CONSUMO_AGUA_CRECIMIENTO_ACTIVO,
    CONSUMO_AGUA_BAJO_CRECIMIENTO,
    INCREMENTO_ALTURA_PINO
)

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.pino import Pino


class PinoService(ArbolService):
    """
    Servicio para operaciones específicas del Pino.
    PATRÓN STRATEGY: Usa AbsorcionSeasonalStrategy para lógica de absorción.
    REFACTORIZADO: Hereda absorver_agua() de CultivoService, usa constantes.
    """

    def __init__(self):
        """Constructor que inyecta la estrategia de absorción."""
        # PATRÓN STRATEGY: Inyección de dependencia a clase base
        super().__init__(AbsorcionSeasonalStrategy())

    def secretar_resina(self, pino: 'Pino') -> None:
        """
        Secreta resina (comportamiento específico del pino).

        Args:
            pino: El pino
        """
        print("Estoy secretando resina")

    def florecer(self, pino: 'Pino') -> bool:
        """
        Determina si el pino puede florecer según la estación.
        REFACTORIZADO: Usa constantes en lugar de magic numbers.

        Args:
            pino: El pino

        Returns:
            True si puede florecer (septiembre a diciembre), False en caso contrario
        """
        mes = datetime.now().month
        return MES_INICIO_FLORACION_PINO <= mes <= MES_FIN_FLORACION_PINO

    def consumir_agua(self, pino: 'Pino') -> int:
        """
        Consume agua y crece según la estación del año.
        REFACTORIZADO: Usa constantes en lugar de magic numbers y listas hardcodeadas.

        Args:
            pino: El pino que consume agua

        Returns:
            Cantidad de agua consumida
        """
        mes = datetime.now().month

        # Temporada de crecimiento activo (otoño, invierno, primavera)
        if mes in MESES_CRECIMIENTO_ACTIVO:
            agua_consumida = CONSUMO_AGUA_CRECIMIENTO_ACTIVO
            self.crecer(pino, INCREMENTO_ALTURA_PINO)
        # Temporada de bajo crecimiento (verano)
        elif mes in MESES_BAJO_CRECIMIENTO:
            agua_consumida = CONSUMO_AGUA_BAJO_CRECIMIENTO
        else:
            agua_consumida = 0

        # Actualizar agua del pino
        pino.set_agua(pino.get_agua() - agua_consumida)
        return agua_consumida

    def mostrar_datos(self, pino: 'Pino') -> None:
        """
        Muestra los datos específicos del pino.

        Args:
            pino: El pino a mostrar
        """
        print(f"Cultivo {pino.__class__.__name__}")
        print(f"Variedad: {pino.get_variedad()}")
        print(f"Altura: {pino.get_altura()}")
