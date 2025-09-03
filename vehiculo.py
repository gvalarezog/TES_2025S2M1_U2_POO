
class Vehiculo:
    '''
    Clase que representa un vehiculo
    '''
    def __init__(self, marca, modelo, color, placa):
        self._marca = marca
        self._modelo = modelo
        self._color = color
        self._placa = placa

    def __str__(self):
        return f'Vehiculo: {self.__dict__.__str__()}'

    @property
    def marca(self):
        return self._marca

    @marca.setter
    def marca(self, marca):
        self._marca = marca

    @property
    def modelo(self):
        return self._modelo

    @modelo.setter
    def modelo(self, modelo):
        self._modelo = modelo

    @property
    def color(self):
        return self._color

    @color.setter
    def color(self, color):
        self._color = color

    @property
    def placa(self):
        return self._placa

    @placa.setter
    def placa(self, placa):
        self._placa = placa

    def arrancar(self):
        print('El vehiculo arranco....')

if __name__ == '__main__':
    objVehiculo1 = Vehiculo(modelo='Sail', marca='Chevrolet', color='Plata',
                           placa='GFF-0258')
    print(objVehiculo1.modelo)
    objVehiculo1.modelo = 'Captiva'
    print(objVehiculo1)
    objVehiculo1.arrancar()
    print('*'.center(50,'*'))
    objVehiculo2 = Vehiculo(modelo='Silver', marca='Chevrolet',
                            color='Rojo', placa='PTT-8746')
    print(objVehiculo2)
