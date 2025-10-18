from python_forestacion.entidades.cultivos.hortaliza import Hortaliza
from python_forestacion.constantes import (
    AGUA_INICIAL_ZANAHORIA,
    SUPERFICIE_ZANAHORIA
)


class Zanahoria(Hortaliza):
    """
    Entidad Zanahoria - solo contiene datos/estado.
    La lógica de comportamiento está en ZanahoriaService.
    REFACTORIZADO: Usa constantes en lugar de valores hardcodeados.
    """

    def __init__(self, is_baby: bool):
        super().__init__(
            agua=AGUA_INICIAL_ZANAHORIA,
            superficie=SUPERFICIE_ZANAHORIA,
            invernadero=False
        )
        self._is_baby_carrot = is_baby

    def is_baby_carrot(self) -> bool:
        """
        Verifica si es baby carrot.

        Returns:
            True si es baby carrot, False en caso contrario
        """
        return self._is_baby_carrot

    def set_baby_carrot(self, baby_carrot: bool) -> None:
        """
        Establece si es baby carrot.

        Args:
            baby_carrot: True si es baby carrot
        """
        self._is_baby_carrot = baby_carrot
