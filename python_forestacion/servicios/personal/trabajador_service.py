"""
Servicio para operaciones sobre Trabajador.
Contiene lógica de ejecución de tareas.
REFACTORIZADO: Actualizado para usar AptoMedico como clase independiente.
"""
# Standard library
from datetime import date
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.personal.trabajador import Trabajador
    from python_forestacion.entidades.personal.herramienta import Herramienta


class TrabajadorService:
    """
    Servicio para operaciones sobre Trabajador.
    """

    @staticmethod
    def _obtener_id_tarea(tarea):
        """
        Función auxiliar para ordenar tareas por ID.
        Reemplaza lambda para mejor legibilidad y rendimiento.

        Args:
            tarea: La tarea

        Returns:
            ID de la tarea
        """
        return tarea.get_id()

    def trabajar(
        self,
        trabajador: 'Trabajador',
        fecha: date,
        util: 'Herramienta'
    ) -> bool:
        """
        Ejecuta las tareas asignadas al trabajador para una fecha específica.
        Solo ejecuta si el trabajador tiene apto médico válido.

        Args:
            trabajador: El trabajador que ejecuta las tareas
            fecha: Fecha de las tareas a ejecutar
            util: Herramienta a utilizar

        Returns:
            True si se ejecutaron tareas, False si no está apto
        """
        if not trabajador.get_apto_medico().esta_apto():
            print(f"El trabajador {trabajador.get_nombre()} no puede trabajar - apto médico inválido")
            return False

        # Crear copia mutable de la lista inmutable antes de ordenar
        tareas_ordenadas = list(trabajador.get_tareas())

        # Ordenar tareas por ID descendente
        # REFACTORIZADO: Eliminada lambda - usar función auxiliar estática
        tareas_ordenadas.sort(key=self._obtener_id_tarea, reverse=True)

        # Ejecutar tareas programadas para hoy
        tarea_ejecutada = False
        for t in tareas_ordenadas:
            if t.get_fecha() == fecha:
                print(f"El trabajador {trabajador.get_nombre()} realizó la tarea "
                      f"{t.get_id()} {t.get_descripcion()} con herramienta: {util.get_nombre()}")
                t.set_estado(True)
                tarea_ejecutada = True

        return tarea_ejecutada

    def asignar_apto_medico(
        self,
        trabajador: 'Trabajador',
        apto: bool,
        fecha_emision: date,
        observaciones: str
    ) -> None:
        """
        Asigna o actualiza el apto médico de un trabajador.

        Args:
            trabajador: El trabajador
            apto: Estado de aptitud
            fecha_emision: Fecha de emisión del certificado
            observaciones: Observaciones médicas
        """
        trabajador.asignar_apto_medico(apto, fecha_emision, observaciones)
        print(f"Apto médico actualizado para: {trabajador.get_nombre()}")
