"""
PATRÓN DE DISEÑO: OBSERVER

Interfaz base para el patrón Observer.
Los observadores se registran en objetos observables y reciben notificaciones
cuando el estado del observable cambia.
"""

from abc import ABC, abstractmethod
from typing import TypeVar, Generic

T = TypeVar('T')


class Observer(ABC, Generic[T]):
    """
    Interfaz base para el patrón Observer.
    Los observadores implementan este protocolo para recibir notificaciones.

    Type Parameters:
        T: Tipo del evento que el observador puede recibir
    """

    @abstractmethod
    def actualizar(self, evento: T) -> None:
        """
        Método llamado cuando el observable notifica un cambio.

        Args:
            evento: El evento que describe el cambio ocurrido
        """
        pass
