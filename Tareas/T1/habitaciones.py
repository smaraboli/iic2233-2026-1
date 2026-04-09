from armas import abrir_csv
from armas import ObjetoAbstracto


class Habitacion(ObjetoAbstracto):
    def __init__(self, nombre, tipo, pasaje_secreto):
        super().__init__(nombre, tipo)
        self.pasaje_secreto = pasaje_secreto
        self.personas = None
# class Oficina(Habitacion):
#     def __init__(self, nombre, pasaje_secreto):
#         super().__init__(nombre, pasaje_secreto)

# class Sala(Habitacion):
#     def __init__(self, nombre, pasaje_secreto):
#         super().__init__(nombre, pasaje_secreto)

# class Patio(Habitacion):
#     def __init__(self, nombre, pasaje_secreto):
#         super().__init__(nombre, pasaje_secreto)


def abrir_habitaciones():
    lista = abrir_csv("habitaciones.csv")
    if lista != None:
        n = 0
        for linea in lista:
            nombre, tipo, pasaje = linea.strip().split(",")
            lista[n] = Habitacion(nombre, tipo, pasaje)
            n += 1
        return lista
    else:
        return None
