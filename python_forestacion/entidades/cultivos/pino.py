from python_forestacion.entidades.cultivos.arbol import Arbol
from python_forestacion.constantes import (
    AGUA_INICIAL_PINO,
    ALTURA_INICIAL_ARBOL,
    SUPERFICIE_PINO
)


class Pino(Arbol):
    """
    Entidad Pino - solo contiene datos/estado.
    La lógica de comportamiento está en PinoService.
    REFACTORIZADO: Usa constantes en lugar de valores hardcodeados.
    """

    def __init__(self, variedad: str):
        super().__init__(
            agua=AGUA_INICIAL_PINO,
            altura=ALTURA_INICIAL_ARBOL,
            superficie=SUPERFICIE_PINO
        )
        self._variedad = variedad

    def get_variedad(self) -> str:
        return self._variedad

    def set_variedad(self, variedad: str) -> None:
        """
        Establece la variedad del pino.

        Args:
            variedad: Variedad de pino
        """
        self._variedad = variedad
