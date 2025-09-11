class Persona:
    """Clase que representa a una persona con nombre, género, edad y dirección"""

    def __init__(self, nombre: str, genero: str, edad: int, direccion: str):
        """
        Inicializa una nueva persona

        Args:
            nombre (str): Nombre de la persona
            genero (str): Género de la persona
            edad (int): Edad de la persona
            direccion (str): Dirección de la persona
        """
        self._nombre = nombre
        self._genero = genero
        self._edad = edad
        self._direccion = direccion

    # Propiedades (getters) para acceso controlado
    @property
    def nombre(self) -> str:
        """Obtiene el nombre de la persona (solo lectura)"""
        return self._nombre

    @property
    def genero(self) -> str:
        """Obtiene el género de la persona"""
        return self._genero

    @property
    def edad(self) -> int:
        """Obtiene la edad de la persona"""
        return self._edad

    @property
    def direccion(self) -> str:
        """Obtiene la dirección de la persona"""
        return self._direccion

    # Setters con validaciones
    @genero.setter
    def genero(self, nuevo_genero: str) -> None:
        """
        Establece un nuevo género con validación

        Args:
            nuevo_genero (str): Nuevo género

        Raises:
            ValueError: Si el género está vacío
        """
        if not nuevo_genero or not nuevo_genero.strip():
            raise ValueError("El género no puede estar vacío")
        self._genero = nuevo_genero.strip()

    @edad.setter
    def edad(self, nueva_edad: int) -> None:
        """
        Establece una nueva edad con validación

        Args:
            nueva_edad (int): Nueva edad

        Raises:
            ValueError: Si la edad es negativa o mayor a 150
        """
        if nueva_edad < 0:
            raise ValueError("La edad no puede ser negativa")
        if nueva_edad > 150:
            raise ValueError("La edad no puede ser mayor a 150 años")
        self._edad = nueva_edad

    @direccion.setter
    def direccion(self, nueva_direccion: str) -> None:
        """
        Establece una nueva dirección con validación

        Args:
            nueva_direccion (str): Nueva dirección

        Raises:
            ValueError: Si la dirección está vacía
        """
        if not nueva_direccion or not nueva_direccion.strip():
            raise ValueError("La dirección no puede estar vacía")
        self._direccion = nueva_direccion.strip()

    def __str__(self) -> str:
        """Representación en string de la persona"""
        return f"Persona: {self._nombre}, {self._edad} años, Género: {self._genero}, Dirección: {self._direccion}"

    def __repr__(self) -> str:
        """Representación oficial del objeto"""
        return f"Persona(nombre='{self._nombre}', genero='{self._genero}', edad={self._edad}, direccion='{self._direccion}')"

    def es_mayor_de_edad(self) -> bool:
        """
        Verifica si la persona es mayor de edad

        Returns:
            bool: True si es mayor de edad (18+), False en caso contrario
        """
        return self._edad >= 18

    def obtener_info(self) -> dict:
        """
        Retorna la información de la persona como diccionario

        Returns:
            dict: Diccionario con la información de la persona
        """
        return {
            'nombre': self._nombre,
            'genero': self._genero,
            'edad': self._edad,
            'direccion': self._direccion,
            'mayor_de_edad': self.es_mayor_de_edad()
        }

    def cumple_anios(self) -> None:
        """Incrementa la edad de la persona en 1 año"""
        self._edad += 1

    def actualizar_direccion(self, nueva_direccion: str) -> None:
        """
        Actualiza la dirección de la persona (método alternativo al setter)

        Args:
            nueva_direccion (str): Nueva dirección

        Raises:
            ValueError: Si la dirección está vacía
        """
        if not nueva_direccion or not nueva_direccion.strip():
            raise ValueError("La dirección no puede estar vacía")
        self._direccion = nueva_direccion.strip()


# Ejemplo de uso
if __name__ == "__main__":
    try:
        # Crear personas usando el método de clase
        persona1 = Persona("Ana Martínez", "Femenino", 25, "Calle Principal 123")
        persona2 = Persona("Carlos López", "Masculino", 16, "Avenida Central 456")

        # Mostrar información
        print(persona1)
        print(persona2)

        # Acceso a atributos a través de propiedades
        print(f"\nNombre: {persona1.nombre}")
        print(f"Edad: {persona1.edad} años")
        print(f"Género: {persona1.genero}")
        print(f"Dirección: {persona1.direccion}")
        print(f"¿Mayor de edad?: {persona1.es_mayor_de_edad()}")

        # Modificar atributos usando los setters
        persona1.edad = 26  # Usando el setter con validación
        persona1.direccion = "Calle Nueva 789"  # Usando el setter con validación
        persona1.genero = "F"  # Usando el setter con validación

        print(f"\nDespués de las modificaciones:")
        print(f"Nueva edad: {persona1.edad} años")
        print(f"Nueva dirección: {persona1.direccion}")
        print(f"Nuevo género: {persona1.genero}")

        # Intentar establecer datos inválidos (generarán error)
        try:
            persona1.edad = -5
        except ValueError as e:
            print(f"\nError al cambiar edad: {e}")

        try:
            persona1.direccion = "   "
        except ValueError as e:
            print(f"Error al cambiar dirección: {e}")

        # Cumpleaños
        print(f"\nAntes del cumpleaños: {persona2.edad} años")
        persona2.cumple_anios()
        print(f"Después del cumpleaños: {persona2.edad} años")
        print(f"¿Mayor de edad ahora?: {persona2.es_mayor_de_edad()}")

        # Obtener información como diccionario
        info = persona1.obtener_info()
        print(f"\nInformación como diccionario: {info}")

        # Mostrar representación oficial
        print(f"\nRepresentación oficial: {repr(persona1)}")

    except ValueError as e:
        print(f"Error al crear persona: {e}")