from datetime import date
from typing import List
from python_forestacion.entidades.personal.apto_medico import AptoMedico
from python_forestacion.entidades.personal.tarea import Tarea


class Trabajador:
    """
    Entidad que representa un trabajador.
    Contiene solo el estado (datos) del trabajador.
    La lógica de trabajar está en TrabajadorService.
    REFACTORIZADO: AptoMedico ahora es una clase independiente.
    REFACTORIZADO: Normalizado modificador de acceso para _dni (privado).
    """

    def __init__(self, dni: int, nombre: str, tareas: List[Tarea]):
        """
        Constructor principal del trabajador.

        Args:
            dni: DNI único del trabajador
            nombre: Nombre completo del trabajador
            tareas: Lista de tareas asignadas
        """
        self._dni = dni
        self._nombre = nombre
        self._tareas = tareas.copy() if tareas else []
        # Inicializar con apto médico por defecto
        self._apto_medico = AptoMedico(True, date.today(), "Estado de salud: bueno")

    # Getters y Setters
    def get_dni(self) -> int:
        """
        Obtiene el DNI del trabajador.

        Returns:
            DNI del trabajador
        """
        return self._dni

    def get_nombre(self) -> str:
        return self._nombre

    def set_nombre(self, nombre: str) -> None:
        self._nombre = nombre

    def get_apto_medico(self) -> AptoMedico:
        return self._apto_medico

    def set_apto_medico(self, apto_medico: AptoMedico) -> None:
        self._apto_medico = apto_medico

    def get_tareas(self) -> List[Tarea]:
        """
        Retorna una copia de la lista de tareas (vista inmutable).
        REFACTORIZADO: Protege el estado interno devolviendo una copia.

        Returns:
            Copia de la lista de tareas
        """
        return self._tareas.copy()

    def set_tareas(self, tareas: List[Tarea]) -> None:
        """Establece la lista de tareas (copia defensiva)"""
        self._tareas = tareas.copy() if tareas else []

    def asignar_apto_medico(self, apto: bool, fecha_emision: date, observaciones: str) -> None:
        """
        Método de conveniencia para asignar un Apto Médico al trabajador.
        REFACTORIZADO: Ahora crea instancia de AptoMedico como clase independiente.

        Args:
            apto: Estado de aptitud
            fecha_emision: Fecha de emisión del certificado
            observaciones: Observaciones médicas
        """
        self._apto_medico = AptoMedico(apto, fecha_emision, observaciones)
