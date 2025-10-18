from typing import Optional


class ForestacionException(Exception):
    """
    Excepción base para todas las excepciones del sistema de forestación.
    Proporciona una jerarquía común y códigos de error estandarizados.

    Todas las excepciones de negocio deben extender de esta clase para mantener
    un manejo de errores consistente y profesional.
    """

    def __init__(self, error_code: str, message: str, user_message: Optional[str] = None,
                 cause: Optional[Exception] = None):
        """
        Constructor completo con todos los parámetros.

        @param error_code: Código único del error (ej: "ERROR 01")
        @param message: Mensaje técnico del error
        @param user_message: Mensaje amigable para el usuario (opcional)
        @param cause: Excepción que causó este error (opcional)
        """
        super().__init__(message)
        self._error_code = error_code
        self._user_message = user_message if user_message else message
        self._cause = cause

    def get_error_code(self) -> str:
        """
        Obtiene el código de error.
        @return Código de error (ej: "ERROR 01")
        """
        return self._error_code

    def get_user_message(self) -> str:
        """
        Obtiene el mensaje amigable para el usuario.
        @return Mensaje para mostrar al usuario
        """
        return self._user_message

    def get_cause(self) -> Optional[Exception]:
        """
        Obtiene la excepción que causó este error.
        @return Excepción causa o None
        """
        return self._cause

    def get_full_message(self) -> str:
        """
        Genera un mensaje completo con código y mensaje.
        @return Mensaje formateado
        """
        return f"{self._error_code} - {self._user_message}"

    def __str__(self) -> str:
        """String representation of the exception"""
        cause_str = f" | Causa: {str(self._cause)}" if self._cause else ""
        return f"{self.get_full_message()}{cause_str}"
