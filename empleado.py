from persona import Persona

class Empleado(Persona):
    """Clase que representa a un empleado con nombre, sueldo y estado de eliminación"""

    def __init__(self, nombre: str, genero: str = None, edad: int = None
                 , direccion: str = None
                 , sueldo: float = None):
        """
        Inicializa un nuevo empleado

        Args:
            nombre (str): Nombre del empleado
            sueldo (float): Sueldo del empleado (debe ser positivo)
        """
        Persona.__init__(self, nombre, genero, edad, direccion)
        self._sueldo = sueldo
        self._eliminado = False  # Por defecto, el empleado no está eliminado

    # Propiedades (getters) para acceso controlado

    @property
    def sueldo(self) -> float:
        """Obtiene el sueldo del empleado"""
        return self._sueldo

    @property
    def eliminado(self) -> bool:
        """Obtiene el estado de eliminación del empleado"""
        return self._eliminado

    # Setters con validaciones
    @sueldo.setter
    def sueldo(self, nuevo_sueldo: float) -> None:
        """
        Establece un nuevo sueldo con validación

        Args:
            nuevo_sueldo (float): Nuevo sueldo (debe ser positivo)

        Raises:
            ValueError: Si el sueldo es negativo
        """
        if nuevo_sueldo < 0:
            raise ValueError("El sueldo no puede ser negativo")
        self._sueldo = nuevo_sueldo

    # Métodos públicos para modificar el estado
    def eliminar(self) -> None:
        """Marca al empleado como eliminado"""
        self._eliminado = True

    def restaurar(self) -> None:
        """Restaura al empleado (lo marca como no eliminado)"""
        self._eliminado = False

    def __str__(self) -> str:
        """Representación en string del empleado"""
        estado = "ELIMINADO" if self._eliminado else "ACTIVO"
        return f"Empleado: {self._nombre}, Sueldo: ${self._sueldo:.2f}, Estado: {estado}"

    def __repr__(self) -> str:
        """Representación oficial del objeto"""
        return f"Empleado(nombre='{self._nombre}', sueldo={self._sueldo}, eliminado={self._eliminado})"

    def aumentar_sueldo(self, porcentaje: float) -> None:
        """
        Aumenta el sueldo del empleado por un porcentaje

        Args:
            porcentaje (float): Porcentaje de aumento (ej: 10 para 10%)

        Raises:
            ValueError: Si el porcentaje es negativo
        """
        if porcentaje < 0:
            raise ValueError("El porcentaje de aumento no puede ser negativo")

        aumento = self._sueldo * (porcentaje / 100)
        self._sueldo += aumento

    def esta_activo(self) -> bool:
        """
        Verifica si el empleado está activo (no eliminado)

        Returns:
            bool: True si está activo, False si está eliminado
        """
        return not self._eliminado

    def obtener_info(self) -> dict:
        """
        Retorna la información del empleado como diccionario

        Returns:
            dict: Diccionario con la información del empleado
        """
        return {
            'nombre': self._nombre,
            'genero': self._genero,
            'edad': self._edad,
            'direccion': self._direccion,
            'sueldo': self._sueldo,
            'eliminado': self._eliminado

        }



# Ejemplo de uso
if __name__ == "__main__":
    try:
        # Crear empleados usando el método de clase
        empleado1 = Empleado(nombre="Juan Pérez", sueldo=50000)
        empleado2 = Empleado(nombre="María García", sueldo=60000)
        empleado3 = Empleado(nombre="Jose García", sueldo=63000, genero='M'
                             , edad=18, direccion='Centro')

        # Mostrar información
        print(empleado1)
        print(empleado2)

        # Acceso a atributos a través de propiedades
        print(f"\nNombre: {empleado1.nombre}")
        print(f"Sueldo actual: ${empleado1.sueldo:.2f}")
        print(f"¿Eliminado?: {empleado1.eliminado}")

        # Modificar sueldo usando el setter
        empleado1.sueldo = 55000  # Usando el setter con validación
        print(f"\nNuevo sueldo: ${empleado1.sueldo:.2f}")

        # Intentar establecer sueldo negativo (generará error)
        try:
            empleado1.sueldo = -1000
        except ValueError as e:
            print(f"Error: {e}")

        # Aumentar sueldo
        empleado1.aumentar_sueldo(10)
        print(f"Después del aumento: {empleado1}")

        # Eliminar empleado
        empleado2.eliminar()
        print(f"Estado de María: {empleado2.esta_activo()}")
        print(empleado2)

        # Restaurar empleado
        empleado2.restaurar()
        print(f"Estado restaurado: {empleado2.esta_activo()}")

        # Obtener información como diccionario
        info = empleado1.obtener_info()
        print(f"\nInformación como diccionario: {info}")

        info = empleado3.obtener_info()
        print(f"\nInformación como diccionario: {info}")

    except ValueError as e:
        print(f"Error al crear empleado: {e}")