from typing import Optional


class Tierra:
    """
    Entidad que representa una tierra o parcela.
    Contiene solo el estado (datos) de la tierra.
    La lógica de negocio está en servicios relacionados.
    """

    def __init__(self, id_padron_catastral: int, superficie: float, domicilio: str):
        self._id = id_padron_catastral
        self._superficie = superficie
        self._domicilio = domicilio
        self._finca: Optional['Plantacion'] = None  # Forward reference

    # Getters y Setters
    def get_id(self) -> int:
        return self._id

    def set_id(self, id_padron_catastral: int) -> None:
        self._id = id_padron_catastral

    def get_superficie(self) -> float:
        return self._superficie

    def set_superficie(self, superficie: float) -> None:
        """
        Establece la superficie de la tierra.
        REFACTORIZADO: Añadida validación para evitar valores negativos o cero.

        Args:
            superficie: Superficie en m²

        Raises:
            ValueError: Si la superficie es negativa o cero
        """
        if superficie <= 0:
            raise ValueError(f"La superficie debe ser mayor a cero: {superficie}m²")
        self._superficie = superficie

    def get_domicilio(self) -> str:
        return self._domicilio

    def set_domicilio(self, domicilio: str) -> None:
        self._domicilio = domicilio

    def get_finca(self) -> Optional['Plantacion']:
        return self._finca

    def set_finca(self, finca: 'Plantacion') -> None:
        self._finca = finca
