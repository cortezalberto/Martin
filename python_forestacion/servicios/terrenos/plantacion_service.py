"""
Servicio para operaciones sobre Plantación.
Contiene toda la lógica de negocio de plantar, regar y cosechar.

REFACTORIZADO: Usa el Singleton de CultivoServiceRegistry y FACTORY METHOD centralizado.
PATRONES APLICADOS:
- SINGLETON: Acceso al registry centralizado
- FACTORY METHOD: Usa CultivoFactory para crear cultivos
"""
from typing import TYPE_CHECKING, Type

from python_forestacion.servicios.cultivos.cultivo_service_registry import CultivoServiceRegistry
from python_forestacion.patrones.factory.cultivo_factory import CultivoFactory
from python_forestacion.constantes import AGUA_MINIMA

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.plantacion import Plantacion
    from python_forestacion.entidades.cultivos.cultivo import Cultivo


class PlantacionService:
    """
    Servicio para operaciones sobre Plantación.
    Usa Factory Method centralizado para crear cultivos.
    """

    def __init__(self):
        """
        Constructor que obtiene la instancia Singleton del registry.
        """
        # PATRÓN SINGLETON: Acceso directo al registry (sin almacenar como variable de instancia)
        pass

    def plantar(
        self,
        plantacion: 'Plantacion',
        especie: str,
        cantidad: int
    ) -> bool:
        """
        Planta cultivos en la plantación validando superficie disponible.

        Args:
            plantacion: La plantación donde plantar
            especie: Tipo de cultivo ("Pino", "Olivo", "Lechuga", "Zanahoria")
            cantidad: Cantidad de cultivos a plantar

        Returns:
            True si se plantó exitosamente

        Raises:
            SuperficieInsuficienteException: Si no hay espacio suficiente
            ValueError: Si la especie no es reconocida
        """
        from python_forestacion.excepciones.superficie_insuficiente_exception import (
            SuperficieInsuficienteException
        )

        # Calcular superficie ocupada
        superficie_ocupada = 0.0
        for cultivo_plantado in plantacion.get_cultivos_interno():
            superficie_ocupada += cultivo_plantado.get_superficie()

        # Calcular superficie disponible
        sup_disponible = plantacion.get_situada_en().get_superficie() - superficie_ocupada

        # Plantar los cultivos validando espacio
        for i in range(cantidad):
            # PATRÓN FACTORY METHOD: Usa el factory centralizado
            cultivo = CultivoFactory.crear_cultivo(especie)

            if cultivo is None:
                raise ValueError(f"Especie de cultivo no reconocida: {especie}")

            superficie_requerida = cultivo.get_superficie()
            sup_disponible -= superficie_requerida

            if sup_disponible >= 0:
                plantacion.get_cultivos_interno().append(cultivo)
                print(f"Se plantó un/a: {cultivo.__class__.__name__}")
            else:
                # Lanzar excepción con información detallada
                raise SuperficieInsuficienteException(
                    cultivo.__class__.__name__,
                    superficie_requerida,
                    sup_disponible + superficie_requerida  # Superficie antes de restar
                )

        return True

    def regar(self, plantacion: 'Plantacion') -> bool:
        """
        Riega todos los cultivos de la plantación.

        Args:
            plantacion: La plantación a regar

        Returns:
            True si se regó exitosamente

        Raises:
            AguaAgotadaException: Si el agua disponible es insuficiente (< AGUA_MINIMA)
        """
        from python_forestacion.excepciones.agua_agotada_exception import AguaAgotadaException

        print(f"Regando finca: {plantacion.get_nombre()}")

        for cultivo in plantacion.get_cultivos_interno():
            agua_actual = plantacion.get_agua_disponible()

            if agua_actual > AGUA_MINIMA:
                agua_absorvida = self._absorver_agua_cultivo(cultivo)
                plantacion.set_agua_disponible(agua_actual - agua_absorvida)
            else:
                # Lanzar excepción con información detallada
                raise AguaAgotadaException(agua_actual, AGUA_MINIMA)

        return True

    def _absorver_agua_cultivo(self, cultivo: 'Cultivo') -> int:
        """
        Delega la absorción de agua al servicio específico del cultivo.
        PATRÓN SINGLETON: Accede directamente a la instancia única.

        Args:
            cultivo: El cultivo que absorbe agua

        Returns:
            Cantidad de agua absorbida
        """
        # Acceso directo al Singleton sin almacenar referencia
        registry = CultivoServiceRegistry.get_instance()
        return registry.absorber_agua(cultivo)

    def consumir(
        self,
        plantacion: 'Plantacion',
        tipo_cultivo: Type['Cultivo']
    ) -> bool:
        """
        Consume (elimina) todos los cultivos de un tipo específico.
        Usado durante la cosecha.

        Args:
            plantacion: La plantación
            tipo_cultivo: Clase del tipo de cultivo a consumir

        Returns:
            True si se consumieron cultivos
        """
        # Iterar en reversa para poder eliminar mientras iteramos
        cultivos_interno = plantacion.get_cultivos_interno()
        for i in range(len(cultivos_interno) - 1, -1, -1):
            cult = cultivos_interno[i]
            if isinstance(cult, tipo_cultivo):
                cultivos_interno.pop(i)

        return True
