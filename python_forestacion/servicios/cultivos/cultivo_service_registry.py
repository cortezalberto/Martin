"""
Registry Pattern para eliminar cadenas de isinstance.
Centraliza el despacho polimórfico a servicios específicos de cultivos.

PATRÓN APLICADO: SINGLETON (Thread-Safe)
- Garantiza una única instancia del registro en toda la aplicación
- Evita múltiples instancias innecesarias del registry
- Thread-safe usando decorador y Lock

Beneficios:
- Cumple con el principio Open/Closed
- Agregar nuevos cultivos no requiere modificar código existente
- Elimina código repetitivo
- Única instancia centralizada del registry
"""
import threading
from typing import Dict, Callable, TYPE_CHECKING

from python_forestacion.servicios.cultivos.pino_service import PinoService
from python_forestacion.servicios.cultivos.olivo_service import OlivoService
from python_forestacion.servicios.cultivos.lechuga_service import LechugaService
from python_forestacion.servicios.cultivos.zanahoria_service import ZanahoriaService

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.cultivo import Cultivo
    from python_forestacion.entidades.cultivos.pino import Pino
    from python_forestacion.entidades.cultivos.olivo import Olivo
    from python_forestacion.entidades.cultivos.lechuga import Lechuga
    from python_forestacion.entidades.cultivos.zanahoria import Zanahoria


class CultivoServiceRegistry:
    """
    Registry Pattern centralizado para servicios de cultivos.
    Implementa SINGLETON thread-safe.
    REFACTORIZADO: Eliminadas lambdas, usando métodos de instancia.
    """

    _instance = None
    _lock = threading.Lock()

    # Métodos auxiliares para absorber agua (reemplazan lambdas)
    def _absorber_agua_pino(self, cultivo):
        """Delega absorción de agua al servicio de Pino."""
        return self._pino_service.absorver_agua(cultivo)

    def _absorber_agua_olivo(self, cultivo):
        """Delega absorción de agua al servicio de Olivo."""
        return self._olivo_service.absorver_agua(cultivo)

    def _absorber_agua_lechuga(self, cultivo):
        """Delega absorción de agua al servicio de Lechuga."""
        return self._lechuga_service.absorver_agua(cultivo)

    def _absorber_agua_zanahoria(self, cultivo):
        """Delega absorción de agua al servicio de Zanahoria."""
        return self._zanahoria_service.absorver_agua(cultivo)

    # Métodos auxiliares para mostrar datos (reemplazan lambdas)
    def _mostrar_datos_pino(self, cultivo):
        """Delega mostrar datos al servicio de Pino."""
        return self._pino_service.mostrar_datos(cultivo)

    def _mostrar_datos_olivo(self, cultivo):
        """Delega mostrar datos al servicio de Olivo."""
        return self._olivo_service.mostrar_datos(cultivo)

    def _mostrar_datos_lechuga(self, cultivo):
        """Delega mostrar datos al servicio de Lechuga."""
        return self._lechuga_service.mostrar_datos(cultivo)

    def _mostrar_datos_zanahoria(self, cultivo):
        """Delega mostrar datos al servicio de Zanahoria."""
        return self._zanahoria_service.mostrar_datos(cultivo)

    def __new__(cls):
        """
        PATRÓN SINGLETON: Garantiza una única instancia.
        Thread-safe usando double-checked locking.
        """
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        """
        PATRÓN SINGLETON: Constructor privado (solo se ejecuta una vez).
        Inicializa todos los servicios y registra sus handlers.
        """
        # Evitar reinicialización en llamadas posteriores
        if self._initialized:
            return

        # Crear servicios de cultivos individuales
        self._pino_service = PinoService()
        self._olivo_service = OlivoService()
        self._lechuga_service = LechugaService()
        self._zanahoria_service = ZanahoriaService()

        # Registrar handlers para absorber agua
        self._absorber_agua_handlers: Dict[type, Callable[['Cultivo'], int]] = {}
        self._mostrar_datos_handlers: Dict[type, Callable[['Cultivo'], None]] = {}

        # Importar las clases de cultivos para el registro
        from python_forestacion.entidades.cultivos.pino import Pino
        from python_forestacion.entidades.cultivos.olivo import Olivo
        from python_forestacion.entidades.cultivos.lechuga import Lechuga
        from python_forestacion.entidades.cultivos.zanahoria import Zanahoria

        # Registrar handlers para absorber agua (sin lambdas - métodos de instancia)
        self._absorber_agua_handlers[Pino] = self._absorber_agua_pino
        self._absorber_agua_handlers[Olivo] = self._absorber_agua_olivo
        self._absorber_agua_handlers[Lechuga] = self._absorber_agua_lechuga
        self._absorber_agua_handlers[Zanahoria] = self._absorber_agua_zanahoria

        # Registrar handlers para mostrar datos (sin lambdas - métodos de instancia)
        self._mostrar_datos_handlers[Pino] = self._mostrar_datos_pino
        self._mostrar_datos_handlers[Olivo] = self._mostrar_datos_olivo
        self._mostrar_datos_handlers[Lechuga] = self._mostrar_datos_lechuga
        self._mostrar_datos_handlers[Zanahoria] = self._mostrar_datos_zanahoria

        self._initialized = True

    @classmethod
    def get_instance(cls) -> 'CultivoServiceRegistry':
        """
        PATRÓN SINGLETON: Método para obtener la única instancia del registry.

        Returns:
            La única instancia de CultivoServiceRegistry
        """
        return cls()

    def absorber_agua(self, cultivo: 'Cultivo') -> int:
        """
        Absorbe agua para cualquier cultivo usando su servicio específico.

        Args:
            cultivo: El cultivo que absorbe agua

        Returns:
            Cantidad de agua absorbida

        Raises:
            ValueError: Si no hay servicio registrado para el tipo de cultivo
        """
        cultivo_type = type(cultivo)
        handler = self._absorber_agua_handlers.get(cultivo_type)

        if handler is None:
            raise ValueError(f"No hay servicio registrado para: {cultivo_type.__name__}")

        return handler(cultivo)

    def mostrar_datos(self, cultivo: 'Cultivo') -> None:
        """
        Muestra los datos de cualquier cultivo usando su servicio específico.

        Args:
            cultivo: El cultivo a mostrar

        Raises:
            ValueError: Si no hay servicio registrado para el tipo de cultivo
        """
        cultivo_type = type(cultivo)
        handler = self._mostrar_datos_handlers.get(cultivo_type)

        if handler is None:
            raise ValueError(f"No hay servicio registrado para: {cultivo_type.__name__}")

        handler(cultivo)
