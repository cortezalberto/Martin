from datetime import date


class AptoMedico:
    """
    Entidad que representa la certificación médica de un trabajador.
    Contiene solo el estado (datos) del apto médico.
    REFACTORIZADO: Extraída de clase interna de Trabajador a clase independiente.
    """

    def __init__(self, apto: bool, fecha_emision: date, observaciones: str):
        """
        Constructor completo para crear un apto médico.

        @param apto: Estado de aptitud (True = apto, False = no apto)
        @param fecha_emision: Fecha de emisión del certificado médico
        @param observaciones: Observaciones médicas del certificado
        """
        self._apto = apto
        self._fecha_emision = fecha_emision
        self._observaciones = observaciones

    # Getters y Setters

    def esta_apto(self) -> bool:
        """
        Verifica si el trabajador está apto médicamente.

        @return True si está apto, False si no está apto
        """
        return self._apto

    def set_apto(self, apto: bool) -> None:
        self._apto = apto

    def get_fecha_emision(self) -> date:
        return self._fecha_emision

    def set_fecha_emision(self, fecha_emision: date) -> None:
        self._fecha_emision = fecha_emision

    def get_observaciones(self) -> str:
        return self._observaciones

    def set_observaciones(self, observaciones: str) -> None:
        self._observaciones = observaciones

    def get_resumen(self) -> str:
        """
        Genera un resumen legible del apto médico.

        @return String con formato: "Apto: [estado] | Fecha: [fecha] | Obs: [observaciones]"
        """
        return f"Apto: {self._apto} | Fecha: {self._fecha_emision} | Obs: {self._observaciones}"
