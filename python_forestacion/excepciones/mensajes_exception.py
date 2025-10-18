"""
Clase centralizadora de todos los mensajes de excepciones del sistema.
Proporciona constantes y métodos para mantener consistencia en los mensajes de error.

Esta clase sigue el patrón de utilidades con constructor privado para evitar instanciación.
"""


class MensajesException:
    # ============================================
    # CÓDIGOS DE ERROR
    # ============================================

    ERROR_CODE_00 = "ERROR 00"
    ERROR_CODE_01 = "ERROR 01"
    ERROR_CODE_02 = "ERROR 02"
    ERROR_CODE_03 = "ERROR 03"
    ERROR_CODE_04 = "ERROR 04"
    ERROR_CODE_05 = "ERROR 05"
    ERROR_CODE_06 = "ERROR 06"
    ERROR_CODE_07 = "ERROR 07"

    # ============================================
    # ERRORES GENERALES
    # ============================================

    # ERROR 00: Error genérico no identificado
    ERROR_00_NO_IDENTIFICADO = "Se produjo un error no identificado en el sistema"

    # ============================================
    # ERRORES DE RIEGO Y AGUA
    # ============================================

    # ERROR 01: Agua agotada en la plantación
    ERROR_01_AGUA_AGOTADA = "Se agotó el agua disponible en la finca"
    ERROR_01_AGUA_AGOTADA_USER_MESSAGE = "No hay suficiente agua disponible para continuar el riego. Nivel de agua crítico."

    @staticmethod
    def get_agua_agotada_detallado_message(agua_disponible: float, agua_minima: float) -> str:
        """
        Genera mensaje detallado de agua agotada.
        @param agua_disponible: Agua disponible en litros
        @param agua_minima: Agua mínima requerida en litros
        @return Mensaje formateado
        """
        return f"Agua insuficiente para riego. Disponible: {agua_disponible:.2f} L, Mínimo requerido: {agua_minima:.2f} L"

    # ============================================
    # ERRORES DE SUPERFICIE Y PLANTACIÓN
    # ============================================

    # ERROR 02: Superficie insuficiente para plantar
    ERROR_02_SUPERFICIE_INSUFICIENTE_PREFIX = "No se pudo plantar: "
    ERROR_02_SUPERFICIE_INSUFICIENTE_SUFFIX = " porque no queda superficie disponible en la finca"

    @staticmethod
    def get_superficie_insuficiente_message(cultivo: str) -> str:
        """
        Genera el mensaje técnico de superficie insuficiente.
        @param cultivo: Nombre del cultivo
        @return Mensaje formateado
        """
        return (MensajesException.ERROR_02_SUPERFICIE_INSUFICIENTE_PREFIX + cultivo +
                MensajesException.ERROR_02_SUPERFICIE_INSUFICIENTE_SUFFIX)

    @staticmethod
    def get_superficie_insuficiente_user_message(cultivo: str) -> str:
        """
        Genera el mensaje para usuario de superficie insuficiente.
        @param cultivo: Nombre del cultivo
        @return Mensaje formateado
        """
        return f"No hay suficiente espacio en la plantación para cultivar {cultivo}"

    @staticmethod
    def get_superficie_insuficiente_detallado_message(cultivo: str, superficie_requerida: float,
                                                       superficie_disponible: float) -> str:
        """
        Genera mensaje detallado de superficie insuficiente.
        @param cultivo: Nombre del cultivo
        @param superficie_requerida: Superficie requerida en m²
        @param superficie_disponible: Superficie disponible en m²
        @return Mensaje formateado
        """
        return f"No se puede plantar {cultivo}. Requiere: {superficie_requerida:.2f} m², Disponible: {superficie_disponible:.2f} m²"

    # ============================================
    # ERRORES DE PERSISTENCIA - ESCRITURA
    # ============================================

    # ERROR 03: Archivo no encontrado al persistir
    ERROR_03_ARCHIVO_NO_ENCONTRADO_ESCRITURA = "No se encontró la ruta del archivo para escritura"

    # ERROR 04: Error de E/S al persistir
    ERROR_04_IO_ESCRITURA = "Se produjo un error de entrada/salida durante la escritura"

    # ============================================
    # ERRORES DE PERSISTENCIA - LECTURA
    # ============================================

    # ERROR 05: Archivo no encontrado al leer
    ERROR_05_ARCHIVO_NO_ENCONTRADO_LECTURA = "No se encontró el archivo para lectura"

    # ERROR 06: Error de E/S al leer
    ERROR_06_IO_LECTURA = "Se produjo un error de entrada/salida durante la lectura"

    # ERROR 07: Error de conversión de clase al deserializar
    ERROR_07_CLASS_NOT_FOUND = "Error de conversión de clase durante la deserialización"

    @staticmethod
    def get_archivo_no_encontrado_message(nombre_archivo: str) -> str:
        """
        Genera mensaje de archivo no encontrado.
        @param nombre_archivo: Nombre del archivo
        @return Mensaje formateado
        """
        return f"No se encontró el archivo: {nombre_archivo}"

    @staticmethod
    def get_io_error_message(nombre_archivo: str) -> str:
        """
        Genera mensaje de error de I/O.
        @param nombre_archivo: Nombre del archivo
        @return Mensaje formateado
        """
        return f"Error de entrada/salida al procesar el archivo: {nombre_archivo}"

    @staticmethod
    def get_class_not_found_message(nombre_archivo: str) -> str:
        """
        Genera mensaje de error de clase no encontrada.
        @param nombre_archivo: Nombre del archivo
        @return Mensaje formateado
        """
        return f"Error de deserialización. Verifique la versión de las clases en: {nombre_archivo}"

    # ============================================
    # MENSAJES DE OPERACIONES EXITOSAS
    # ============================================

    @staticmethod
    def get_persistencia_exitosa_message(propietario: str) -> str:
        """
        Genera mensaje de persistencia exitosa.
        @param propietario: Nombre del propietario
        @return Mensaje formateado
        """
        return f"Registro persistido exitosamente: {propietario}"

    @staticmethod
    def get_lectura_exitosa_message(propietario: str) -> str:
        """
        Genera mensaje de lectura exitosa.
        @param propietario: Nombre del propietario
        @return Mensaje formateado
        """
        return f"Registro leído exitosamente: {propietario}"

    def __init__(self):
        """Constructor privado para prevenir instanciación"""
        raise AssertionError("Esta clase no debe ser instanciada")
