class Contacto:
    """
    Capa de modelos.
    Representa los datos de un contacto dentro del sistema.
    """

    def __init__(self, nombre: str, telefono: str):
        self._nombre = nombre.strip()
        self._telefono = telefono.strip()

    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def telefono(self) -> str:
        return self._telefono

    def __str__(self) -> str:
        return f"{self.nombre} - {self.telefono}"