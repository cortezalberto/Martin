class Herramienta:
    """
    Entidad que representa una herramienta de trabajo.
    Contiene solo el estado (datos) de la herramienta.
    REFACTORIZADO: Normalizado modificador de acceso para _id (privado).
    """

    def __init__(self, id_herramienta: int, nombre: str, certificado_hys: bool):
        self._id = id_herramienta
        self._nombre = nombre
        self._certificado_hys = certificado_hys

    # Getters y Setters
    def get_id(self) -> int:
        return self._id

    def get_nombre(self) -> str:
        return self._nombre

    def set_nombre(self, nombre: str) -> None:
        self._nombre = nombre

    def get_certificado(self) -> bool:
        return self._certificado_hys

    def set_certificado(self, certificado_hys: bool) -> None:
        self._certificado_hys = certificado_hys
