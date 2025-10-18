"""
PATRÓN DE DISEÑO: OBSERVER

Clase base para el patrón Observer.
Proporciona funcionalidad común para gestionar observadores y notificarles cambios.

Este patrón permite una relación uno-a-muchos entre objetos, de manera que cuando
un objeto cambia de estado, todos sus dependientes son notificados automáticamente.
"""

from typing import TypeVar, Generic, List
from .observer import Observer

T = TypeVar('T')


class Observable(Generic[T]):
    """
    Clase base para el patrón Observer.
    Proporciona funcionalidad común para gestionar observadores y notificarles cambios.

    Type Parameters:
        T: Tipo del evento que este observable puede emitir
    """

    def __init__(self):
        self._observadores: List[Observer[T]] = []

    def agregar_observador(self, observador: Observer[T]) -> None:
        """
        Registra un nuevo observador.

        Args:
            observador: El observador a registrar
        """
        if observador is not None and observador not in self._observadores:
            self._observadores.append(observador)

    def eliminar_observador(self, observador: Observer[T]) -> None:
        """
        Elimina un observador registrado.

        Args:
            observador: El observador a eliminar
        """
        if observador in self._observadores:
            self._observadores.remove(observador)

    def notificar_observadores(self, evento: T) -> None:
        """
        Notifica a todos los observadores registrados sobre un cambio de estado.

        Args:
            evento: El evento que describe el cambio
        """
        for observador in self._observadores:
            observador.actualizar(evento)

    def limpiar_observadores(self) -> None:
        """
        Elimina todos los observadores registrados.
        """
        self._observadores.clear()