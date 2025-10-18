from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.mensajes_exception import MensajesException


class SuperficieInsuficienteException(ForestacionException):
    """
    Excepción lanzada cuando no hay suficiente superficie disponible para plantar un cultivo.
    Extiende de ForestacionException para mantener consistencia en el manejo de errores.
    """

    def __init__(self, tipo_cultivo: str, superficie_requerida: float = 0.0,
                 superficie_disponible: float = 0.0):
        """
        Constructor detallado con información de superficies.

        @param tipo_cultivo: Nombre del tipo de cultivo
        @param superficie_requerida: Superficie requerida para plantar (m²)
        @param superficie_disponible: Superficie disponible en la plantación (m²)
        """
        if superficie_requerida == 0.0 and superficie_disponible == 0.0:
            # Constructor básico
            super().__init__(
                MensajesException.ERROR_CODE_02,
                MensajesException.get_superficie_insuficiente_message(tipo_cultivo),
                MensajesException.get_superficie_insuficiente_user_message(tipo_cultivo)
            )
        else:
            # Constructor con detalles
            super().__init__(
                MensajesException.ERROR_CODE_02,
                MensajesException.get_superficie_insuficiente_message(tipo_cultivo),
                MensajesException.get_superficie_insuficiente_detallado_message(
                    tipo_cultivo, superficie_requerida, superficie_disponible
                )
            )

        self._tipo_cultivo = tipo_cultivo
        self._superficie_requerida = superficie_requerida
        self._superficie_disponible = superficie_disponible

    def get_tipo_cultivo(self) -> str:
        return self._tipo_cultivo

    def get_superficie_requerida(self) -> float:
        return self._superficie_requerida

    def get_superficie_disponible(self) -> float:
        return self._superficie_disponible
