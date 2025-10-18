from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.mensajes_exception import MensajesException


class AguaAgotadaException(ForestacionException):
    """
    Excepción lanzada cuando el agua disponible en la plantación es insuficiente para riego.
    Extiende de ForestacionException para mantener consistencia en el manejo de errores.
    """

    def __init__(self, agua_disponible: float = 0.0, agua_minima: float = 10.0):
        """
        Constructor con información detallada de agua.

        @param agua_disponible: Cantidad de agua disponible actualmente (litros)
        @param agua_minima: Cantidad mínima de agua requerida (litros)
        """
        if agua_disponible == 0.0 and agua_minima == 10.0:
            # Constructor básico
            super().__init__(
                MensajesException.ERROR_CODE_01,
                MensajesException.ERROR_01_AGUA_AGOTADA,
                MensajesException.ERROR_01_AGUA_AGOTADA_USER_MESSAGE
            )
        else:
            # Constructor con detalles
            super().__init__(
                MensajesException.ERROR_CODE_01,
                MensajesException.ERROR_01_AGUA_AGOTADA,
                MensajesException.get_agua_agotada_detallado_message(agua_disponible, agua_minima)
            )

        self._agua_disponible = agua_disponible
        self._agua_minima = agua_minima

    def get_agua_disponible(self) -> float:
        return self._agua_disponible

    def get_agua_minima(self) -> float:
        return self._agua_minima
