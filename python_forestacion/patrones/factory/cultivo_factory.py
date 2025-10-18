"""
============================================================================
PATRÓN DE DISEÑO: FACTORY METHOD
============================================================================

Factory Method proporciona una interfaz para crear objetos en una superclasa,
pero permite a las subclases alterar el tipo de objetos que se crearán.

En este caso, encapsula la lógica de creación de diferentes tipos de cultivos
basándose en el nombre de la especie.

Beneficios:
- Encapsula la lógica de creación de objetos
- Permite agregar nuevos tipos de cultivos sin modificar el código cliente
- Centraliza la creación de instancias en un solo lugar
- Hace el código más mantenible y extensible
"""

from typing import Optional, Any


class CultivoFactory:
    """
    Factory Method para crear cultivos según el tipo especificado.
    REFACTORIZADO: Eliminadas lambdas, usando métodos estáticos auxiliares.
    """

    @staticmethod
    def _crear_pino():
        """Crea una instancia de Pino con sus parámetros por defecto."""
        from ...entidades.cultivos.pino import Pino
        print("   [+] Creando Pino con madera tipo 'cedro'")
        return Pino("cedro")

    @staticmethod
    def _crear_olivo():
        """Crea una instancia de Olivo con sus parámetros por defecto."""
        from ...entidades.cultivos.olivo import Olivo
        from ...entidades.cultivos.tipo_aceituna import TipoAceituna
        print("   [+] Creando Olivo con aceituna NEGRA")
        return Olivo(TipoAceituna.NEGRA)

    @staticmethod
    def _crear_lechuga():
        """Crea una instancia de Lechuga con sus parámetros por defecto."""
        from ...entidades.cultivos.lechuga import Lechuga
        print("   [+] Creando Lechuga variedad 'Mantecosa'")
        return Lechuga("Mantecosa")

    @staticmethod
    def _crear_zanahoria():
        """Crea una instancia de Zanahoria con sus parámetros por defecto."""
        from ...entidades.cultivos.zanahoria import Zanahoria
        print("   [+] Creando Zanahoria organica")
        return Zanahoria(True)

    @staticmethod
    def crear_cultivo(especie: str) -> Optional[Any]:
        """
        PATRÓN FACTORY METHOD: Crea cultivos según el tipo especificado.

        Este método encapsula toda la lógica de creación de cultivos,
        permitiendo que el código cliente no necesite conocer los detalles
        de construcción de cada tipo de cultivo.

        Args:
            especie: Nombre de la especie ("Pino", "Olivo", "Lechuga", "Zanahoria")

        Returns:
            Cultivo creado o None si no se reconoce la especie
        """
        print(f"[PATRON FACTORY] Creando cultivo de tipo: {especie}")

        # Diccionario de funciones factory (sin lambdas - métodos estáticos)
        factories = {
            "Pino": CultivoFactory._crear_pino,
            "Olivo": CultivoFactory._crear_olivo,
            "Lechuga": CultivoFactory._crear_lechuga,
            "Zanahoria": CultivoFactory._crear_zanahoria
        }

        cultivo = None
        if especie in factories:
            cultivo = factories[especie]()
        else:
            print(f"   [!] Especie no reconocida: {especie}")

        if cultivo is not None:
            print("   [OK] Cultivo creado exitosamente")

        return cultivo

    @staticmethod
    def _crear_pino_personalizado(parametro):
        """Crea Pino con parámetro personalizado."""
        from ...entidades.cultivos.pino import Pino
        return Pino(parametro)

    @staticmethod
    def _crear_olivo_personalizado(parametro):
        """Crea Olivo con parámetro personalizado."""
        from ...entidades.cultivos.olivo import Olivo
        return Olivo(parametro)

    @staticmethod
    def _crear_lechuga_personalizada(parametro):
        """Crea Lechuga con parámetro personalizado."""
        from ...entidades.cultivos.lechuga import Lechuga
        return Lechuga(parametro)

    @staticmethod
    def _crear_zanahoria_personalizada(parametro):
        """Crea Zanahoria con parámetro personalizado."""
        from ...entidades.cultivos.zanahoria import Zanahoria
        return Zanahoria(parametro)

    @staticmethod
    def crear_cultivo_personalizado(especie: str, parametro: Any) -> Optional[Any]:
        """
        Sobrecarga del método factory que permite especificar parámetros personalizados.

        Args:
            especie: Tipo de cultivo base
            parametro: Parámetro específico del cultivo

        Returns:
            Cultivo personalizado o None si no se reconoce la especie
        """
        print(f"[PATRON FACTORY] Creando cultivo personalizado de tipo: {especie}")

        # Diccionario de funciones factory personalizadas (sin lambdas)
        factories = {
            "Pino": CultivoFactory._crear_pino_personalizado,
            "Olivo": CultivoFactory._crear_olivo_personalizado,
            "Lechuga": CultivoFactory._crear_lechuga_personalizada,
            "Zanahoria": CultivoFactory._crear_zanahoria_personalizada
        }

        factory_func = factories.get(especie)
        if factory_func:
            return factory_func(parametro)
        return None
