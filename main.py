from cliente import Cliente
from empleado import Empleado
from persona import Persona
from vehiculo import Vehiculo

v1 = Vehiculo(marca='Ford', modelo='Fiesta', color = 'Negro', placa = 'GTE-1234')
print(v1)

p1 = Persona(nombre='Luis Perez', genero='M', direccion='Centro', edad=25)
print(p1)

c1 = Cliente(nombre='Carlos Perez', genero='M', direccion='Sur', edad=30
             , id_cliente='CLI-001', vip=True, fecha_registro='2025-08-01')
c2 = Cliente(nombre='Carlos Perez', genero='M', direccion='Sur', edad=48
             , id_cliente='CLI-001', vip=True, fecha_registro='2025-08-01')
print(c1)
e1 = Empleado(nombre='Maria Perez', genero='F', direccion='Centro', edad=25
              ,sueldo=50000)
e2 = Empleado(nombre='Maria Perez', genero='F', direccion='Centro', edad=36
              ,sueldo=50000)
print(e1)

lista_personas = [p1, c1, e1, c2, e2]

def calcula_promedio_edad(personas):
    suma_edad = 0
    for persona in personas:
        if isinstance(persona, Cliente):
            print('Es un cliente')
        elif isinstance(persona, Empleado):
            print('Es un empleado')
        else:
            print('Es un persona')
        suma_edad += persona.edad
    return suma_edad/len(personas)

print(calcula_promedio_edad(lista_personas))