from armas import abrir_csv
from armas import ObjetoAbstracto

class Personaje(ObjetoAbstracto):
    def __init__(self, nombre, tipo, r_o, r_s, r_p):
        super().__init__(nombre, tipo)
        self.respuesta_oficina = r_o
        self.respuesta_sala = r_s
        self.respuesta_patio = r_p
        self.pistas = {"Inocentes": set(), "Armas": set(), "Habitaciones": set()}
    
    def agregar_pistas(self,pistas):
        self.pistas = pistas

def abrir_personajes():
    lista = abrir_csv("personajes.csv")
    n = 0
    for linea in lista:
        nombre , tipo, o, s, p = linea.strip().split(",")
        lista[n] = Personaje(nombre, tipo, o, s, p)
        n += 1
    return lista