from modelos.contacto import Contacto


class ContactoServicio:
    """
    Capa de servicios.
    Aquí se concentra la lógica del negocio:
    validar, registrar y consultar contactos.
    """

    def __init__(self):
        self._contactos = []

    def agregar_contacto(self, nombre: str, telefono: str) -> Contacto:
        nombre = nombre.strip()
        telefono = telefono.strip()

        if not nombre:
            raise ValueError("El nombre no puede estar vacío.")

        if len(nombre) < 3:
            raise ValueError("El nombre debe tener al menos 3 caracteres.")

        if not telefono:
            raise ValueError("El teléfono no puede estar vacío.")

        if not telefono.isdigit():
            raise ValueError("El teléfono debe contener solo números.")

        if len(telefono) != 10:
            raise ValueError("El teléfono debe tener exactamente 10 dígitos.")

        contacto = Contacto(nombre, telefono)
        self._contactos.append(contacto)
        return contacto

    def listar_contactos(self):
        return self._contactos

    def obtener_contacto(self, indice: int) -> Contacto:
        return self._contactos[indice]

    def cantidad_contactos(self) -> int:
        return len(self._contactos)