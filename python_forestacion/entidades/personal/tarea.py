from datetime import date


class Tarea:
    """
    Entidad que representa una tarea asignada a un trabajador.
    Contiene solo el estado (datos) de la tarea.
    """

    def __init__(self, id_tarea: int, fecha: date, descripcion: str):
        self._id = id_tarea
        self._fecha = fecha
        self._descripcion = descripcion
        self._estado = False

    # Getters y Setters
    def get_id(self) -> int:
        return self._id

    def set_id(self, id_tarea: int) -> None:
        self._id = id_tarea

    def get_fecha(self) -> date:
        return self._fecha

    def set_fecha(self, fecha: date) -> None:
        self._fecha = fecha

    def get_descripcion(self) -> str:
        return self._descripcion

    def set_descripcion(self, descripcion: str) -> None:
        self._descripcion = descripcion

    def is_estado(self) -> bool:
        return self._estado

    def set_estado(self, estado: bool) -> None:
        self._estado = estado
