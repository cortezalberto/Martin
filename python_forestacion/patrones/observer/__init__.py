"""
Patrón Observer.
Permite que objetos observables notifiquen a observadores cuando cambia su estado.
"""

from .observer import Observer
from .observable import Observable

__all__ = ['Observer', 'Observable']
