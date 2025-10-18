from enum import Enum
from typing import Optional
from python_forestacion.excepciones.forestacion_exception import ForestacionException
from python_forestacion.excepciones.mensajes_exception import MensajesException


class TipoOperacion(Enum):
    """Tipos de operaciones de persistencia."""
    ESCRITURA = "ESCRITURA"
    LECTURA = "LECTURA"


class PersistenciaException(ForestacionException):
    """
    Excepción lanzada cuando ocurre un error durante operaciones de persistencia (lectura/escritura).
    Extiende de ForestacionException para mantener consistencia en el manejo de errores.
    """

    def __init__(self, tipo_operacion: TipoOperacion, nombre_archivo: str, cause: Optional[Exception] = None,
                 error_code: Optional[str] = None, message: Optional[str] = None, user_message: Optional[str] = None):
        """
        Constructor para errores de persistencia.

        @param tipo_operacion: Tipo de operación (lectura o escritura)
        @param nombre_archivo: Nombre del archivo que causó el error
        @param cause: Excepción original
        @param error_code: Código de error (opcional, se calcula si no se proporciona)
        @param message: Mensaje técnico (opcional, se calcula si no se proporciona)
        @param user_message: Mensaje para usuario (opcional, se calcula si no se proporciona)
        """
        # Si no se proporcionan los mensajes, calcularlos según el tipo de operación
        if error_code is None:
            if tipo_operacion == TipoOperacion.ESCRITURA:
                error_code = MensajesException.ERROR_CODE_03
                message = MensajesException.ERROR_03_ARCHIVO_NO_ENCONTRADO_ESCRITURA
            else:
                error_code = MensajesException.ERROR_CODE_05
                message = MensajesException.ERROR_05_ARCHIVO_NO_ENCONTRADO_LECTURA
            user_message = MensajesException.get_archivo_no_encontrado_message(nombre_archivo)

        super().__init__(error_code, message, user_message, cause)
        self._tipo_operacion = tipo_operacion

    @staticmethod
    def from_io_exception(tipo_operacion: TipoOperacion, nombre_archivo: str, io_exception: Exception) -> 'PersistenciaException':
        """
        Constructor para errores de I/O.

        @param tipo_operacion: Tipo de operación (lectura o escritura)
        @param nombre_archivo: Nombre del archivo que causó el error
        @param io_exception: Excepción de I/O original
        @return PersistenciaException configurada para error de I/O
        """
        if tipo_operacion == TipoOperacion.ESCRITURA:
            error_code = MensajesException.ERROR_CODE_04
            message = MensajesException.ERROR_04_IO_ESCRITURA
        else:
            error_code = MensajesException.ERROR_CODE_06
            message = MensajesException.ERROR_06_IO_LECTURA

        user_message = MensajesException.get_io_error_message(nombre_archivo)

        return PersistenciaException(
            tipo_operacion=tipo_operacion,
            nombre_archivo=nombre_archivo,
            cause=io_exception,
            error_code=error_code,
            message=message,
            user_message=user_message
        )

    @staticmethod
    def from_class_not_found_exception(nombre_archivo: str, cause: Exception) -> 'PersistenciaException':
        """
        Constructor para error de clase no encontrada durante deserialización.

        @param nombre_archivo: Nombre del archivo que causó el error
        @param cause: Excepción original
        @return PersistenciaException configurada para error de clase no encontrada
        """
        return PersistenciaException(
            tipo_operacion=TipoOperacion.LECTURA,
            nombre_archivo=nombre_archivo,
            cause=cause,
            error_code=MensajesException.ERROR_CODE_07,
            message=MensajesException.ERROR_07_CLASS_NOT_FOUND,
            user_message=MensajesException.get_class_not_found_message(nombre_archivo)
        )

    def get_tipo_operacion(self) -> TipoOperacion:
        return self._tipo_operacion
