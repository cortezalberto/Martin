"""
Servicio de orquestación para gestión de múltiples fincas.
Coordina operaciones entre diferentes dominios (cultivos, riego, plantaciones).

REFACTORIZADO: Usa Singleton para acceder al registry.
PATRÓN APLICADO: Utiliza SINGLETON para acceder al registry centralizado.
REFACTORIZADO: Corregido método regar() para usar daemon threads correctamente.
"""
import time
from typing import List, Type, TypeVar, TYPE_CHECKING

from python_forestacion.servicios.cultivos.cultivo_service_registry import CultivoServiceRegistry
from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService
from python_forestacion.servicios.negocio.paquete import Paquete

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.registro_forestal import RegistroForestal
    from python_forestacion.entidades.cultivos.cultivo import Cultivo

# TypeVar para tipo-seguridad en cosechar
T = TypeVar('T', bound='Cultivo')


class FincasService:
    """
    Servicio de orquestación para gestión de múltiples fincas.
    """

    def __init__(self):
        """
        Constructor que inicializa servicios.
        """
        self._fincas: List['RegistroForestal'] = []

        # Servicios colaboradores
        self._plantacion_service = PlantacionService()
        # PATRÓN SINGLETON: Acceso directo sin almacenar referencia

    def add_finca(self, finca: 'RegistroForestal') -> None:
        """
        Agrega una finca a la lista de fincas gestionadas.

        Args:
            finca: Registro forestal a agregar
        """
        self._fincas.append(finca)

    def remover_finca(self, finca: 'RegistroForestal') -> None:
        """
        Remueve una finca de la lista de fincas gestionadas.

        Args:
            finca: Registro forestal a remover
        """
        self._fincas.remove(finca)

    def fumigar(self, id_finca: int, insecticida: str) -> None:
        """
        Fumiga todos los cultivos de una finca específica.

        Args:
            id_finca: ID de la finca a fumigar
            insecticida: Tipo de insecticida a aplicar
        """
        for finca in self._fincas:
            if finca.get_plantacion().get_id() == id_finca:
                for c in finca.get_plantacion().get_cultivos():
                    print("Se esta fumigando el cultivo:")
                    self._mostrar_datos_cultivo(c)
                    print(f"Con el insecticida: {insecticida}")

    def regar(self) -> None:
        """
        Activa el sistema de riego automatizado para todas las fincas.
        REFACTORIZADO: Usa correctamente threads daemon con start() en lugar de ThreadPoolExecutor.

        Raises:
            InterruptedError: Si el hilo es interrumpido
        """
        from python_forestacion.riego.sensores.temperatura_reader_task import TemperaturaReaderTask
        from python_forestacion.riego.sensores.humedad_reader_task import HumedadReaderTask
        from python_forestacion.riego.control.control_riego_task import ControlRiegoTask
        from python_forestacion.constantes import THREAD_JOIN_TIMEOUT

        for finca in self._fincas:
            tarea_temp = TemperaturaReaderTask()
            tarea_hum = HumedadReaderTask()
            tarea_control = ControlRiegoTask(
                tarea_temp,
                tarea_hum,
                finca.get_plantacion(),
                self._plantacion_service
            )

            # Usar el patrón ya implementado con daemon threads
            tarea_temp.start()
            tarea_hum.start()
            tarea_control.start()

            # Lo dejamos correr un tiempo (20 segundos)
            time.sleep(20)

            # Al terminar, detenemos todos los hilos
            tarea_temp.detener()
            tarea_hum.detener()
            tarea_control.detener()

            # Esperar a que terminen con timeout
            tarea_temp.join(timeout=THREAD_JOIN_TIMEOUT)
            tarea_hum.join(timeout=THREAD_JOIN_TIMEOUT)
            tarea_control.join(timeout=THREAD_JOIN_TIMEOUT)

    def cosechar_yempaquetar(self, tipo_cultivo: Type[T]) -> Paquete[T]:
        """
        Cosecha todos los cultivos de un tipo específico y los empaqueta.
        Usa generics con bounded wildcards para tipo-seguridad.

        Args:
            tipo_cultivo: Clase del tipo de cultivo a cosechar

        Returns:
            Paquete con los cultivos cosechados
        """
        caja = Paquete[T]()

        for finca in self._fincas:
            for cult in finca.get_plantacion().get_cultivos():
                if isinstance(cult, tipo_cultivo):
                    caja.add_item(cult)

            self._plantacion_service.consumir(finca.get_plantacion(), tipo_cultivo)
            print(f"Se cosecharon los/las {tipo_cultivo.__name__}s "
                  f"de la finca {finca.get_plantacion().get_nombre()}")

        return caja

    def _mostrar_datos_cultivo(self, cultivo: 'Cultivo') -> None:
        """
        Delega mostrar datos al servicio específico del cultivo.
        REFACTORIZADO: Usa Registry Pattern eliminando isinstance cascades.
        PATRÓN SINGLETON: Accede directamente a la instancia única.

        Args:
            cultivo: El cultivo a mostrar
        """
        # Acceso directo al Singleton
        registry = CultivoServiceRegistry.get_instance()
        registry.mostrar_datos(cultivo)
