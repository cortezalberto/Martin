from python_forestacion.entidades.cultivos.arbol import Arbol
from python_forestacion.entidades.cultivos.tipo_aceituna import TipoAceituna
from python_forestacion.constantes import (
    AGUA_INICIAL_OLIVO,
    SUPERFICIE_OLIVO
)


class Olivo(Arbol):
    """
    Entidad Olivo - solo contiene datos/estado.
    La lógica de comportamiento está en OlivoService.
    REFACTORIZADO: Usa constantes en lugar de valores hardcodeados.
    """

    def __init__(self, tipo: TipoAceituna):
        super().__init__(
            agua=AGUA_INICIAL_OLIVO,
            altura=0.5,  # Altura específica del olivo
            superficie=SUPERFICIE_OLIVO
        )
        self._fruto = tipo

    def get_fruto(self) -> TipoAceituna:
        return self._fruto

    def set_fruto(self, fruto: TipoAceituna) -> None:
        """
        Establece el tipo de aceituna del olivo.

        Args:
            fruto: Tipo de aceituna
        """
        self._fruto = fruto
