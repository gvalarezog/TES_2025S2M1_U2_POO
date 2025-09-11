from persona import Persona

class Cliente(Persona):
    """Clase que representa a un cliente, hereda de Persona"""

    def __init__(self, nombre: str, genero: str, edad: int, direccion: str,
                 id_cliente: str, vip: bool = False, fecha_registro: str = None):
        """
        Inicializa un nuevo cliente

        Args:
            nombre (str): Nombre del cliente
            genero (str): Género del cliente
            edad (int): Edad del cliente
            direccion (str): Dirección del cliente
            id_cliente (str): ID único del cliente
            vip (bool): Indica si es cliente VIP (por defecto False)
            fecha_registro (str): Fecha de registro (por defecto None)
        """
        # Llamar al constructor de la clase padre
        Persona.__init__(self, nombre, genero, edad, direccion)

        # Atributos específicos de Cliente
        self._id_cliente = id_cliente
        self._vip = vip
        self._fecha_registro = fecha_registro

    # Propiedades (getters) para acceso controlado
    @property
    def id_cliente(self) -> str:
        """Obtiene el ID del cliente (solo lectura)"""
        return self._id_cliente

    @property
    def vip(self) -> bool:
        """Obtiene el estado VIP del cliente"""
        return self._vip

    @property
    def fecha_registro(self) -> str:
        """Obtiene la fecha de registro del cliente"""
        return self._fecha_registro

    # Setters con validaciones
    @vip.setter
    def vip(self, es_vip: bool) -> None:
        """
        Establece el estado VIP del cliente

        Args:
            es_vip (bool): Nuevo estado VIP
        """
        self._vip = bool(es_vip)

    @fecha_registro.setter
    def fecha_registro(self, nueva_fecha: str) -> None:
        """
        Establece una nueva fecha de registro

        Args:
            nueva_fecha (str): Nueva fecha de registro

        Raises:
            ValueError: Si la fecha está vacía
        """
        if not nueva_fecha or not nueva_fecha.strip():
            raise ValueError("La fecha de registro no puede estar vacía")
        self._fecha_registro = nueva_fecha.strip()

    def __str__(self) -> str:
        """Representación en string del cliente"""
        estado_vip = "VIP" if self._vip else "Normal"
        fecha = self._fecha_registro if self._fecha_registro else "No registrada"
        return (f"Cliente {self._id_cliente} ({estado_vip}): {self.nombre}, "
                f"{self.edad} años, Registro: {fecha}")

    def __repr__(self) -> str:
        """Representación oficial del objeto"""
        return (f"Cliente(nombre='{self.nombre}', genero='{self.genero}', "
                f"edad={self.edad}, direccion='{self.direccion}', "
                f"id_cliente='{self._id_cliente}', vip={self._vip}, "
                f"fecha_registro='{self._fecha_registro}')")

    def obtener_info_completa(self) -> dict:
        """
        Retorna la información completa del cliente como diccionario
        Incluye tanto los atributos de Persona como los de Cliente

        Returns:
            dict: Diccionario con toda la información del cliente
        """
        info_persona = super().obtener_info()
        info_cliente = {
            'id_cliente': self._id_cliente,
            'vip': self._vip,
            'fecha_registro': self._fecha_registro
        }

        # Combinar ambos diccionarios
        return {**info_persona, **info_cliente}

    def es_cliente_vip(self) -> bool:
        """
        Verifica si el cliente es VIP

        Returns:
            bool: True si es cliente VIP, False en caso contrario
        """
        return self._vip

    def actualizar_estado_vip(self, es_vip: bool) -> None:
        """
        Actualiza el estado VIP del cliente (metodo alternativo al setter)

        Args:
            es_vip (bool): Nuevo estado VIP
        """
        self._vip = bool(es_vip)


# Ejemplo de uso
if __name__ == "__main__":
    try:
        # Crear clientes
        cliente1 = Cliente("Laura Rodríguez", "Femenino", 30, "Av. Libertad 123",
                           "CLI-001", True, "2024-01-15")
        cliente2 = Cliente("Pedro Sánchez", "Masculino", 25, "Calle Mayor 456",
                           "CLI-002", False)

        # Mostrar información
        print(cliente1)
        print(cliente2)

        # Acceso a atributos heredados y propios
        print(f"\nInformación del cliente VIP:")
        print(f"ID: {cliente1.id_cliente}")
        print(f"Nombre: {cliente1.nombre}")
        print(f"Edad: {cliente1.edad}")
        print(f"¿Es VIP?: {cliente1.vip}")
        print(f"Fecha registro: {cliente1.fecha_registro}")
        print(f"¿Mayor de edad?: {cliente1.es_mayor_de_edad()}")

        # Modificar atributos usando los setters
        cliente2.vip = True  # Convertir a cliente VIP
        cliente2.fecha_registro = "2024-02-20"  # Establecer fecha de registro

        print(f"\nDespués de las modificaciones:")
        print(f"Cliente 2 es VIP: {cliente2.vip}")
        print(f"Fecha registro cliente 2: {cliente2.fecha_registro}")

        # Usar métodos de la clase padre
        cliente1.edad = 31  # Setter heredado de Persona
        print(f"\nNueva edad de Laura: {cliente1.edad} años")

        # Intentar establecer fecha vacía (generará error)
        try:
            cliente1.fecha_registro = "   "
        except ValueError as e:
            print(f"Error al cambiar fecha: {e}")

        # Obtener información completa
        info_completa = cliente1.obtener_info_completa()
        print(f"\nInformación completa del cliente:")
        for key, value in info_completa.items():
            print(f"  {key}: {value}")

        # Mostrar representación oficial
        print(f"\nRepresentación oficial: {repr(cliente1)}")

    except ValueError as e:
        print(f"Error: {e}")