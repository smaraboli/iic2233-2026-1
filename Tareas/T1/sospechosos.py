from armas import abrir_csv
from armas import ObjetoAbstracto


class Personaje(ObjetoAbstracto):
    def __init__(self, nombre, tipo, r_o, r_s, r_p):
        super().__init__(nombre, tipo)
        self.respuesta_oficina = r_o
        self.respuesta_sala = r_s
        self.respuesta_patio = r_p
        self.pistas = {"Personajes": set(), "Armas": set(),
                       "Habitaciones": set()}
        self.ya_respondido = {
            "Personajes": set(), "Armas": set(), "Habitaciones": set()}

    def dar_pistas(self, pistas):
        self.pistas = pistas

    def agregar_pista(self, pista):
        for p in self.pistas:
            if pista[0] == p:
                self.pistas[p].add(pista[1])

    def responder_consulta(self, consulta):
        # print(f"Consulta: {consulta[1]}, {type(consulta[1])}")
        # print(f"Lo que yo sé: {self.pistas[consulta[0]]}, {type(self.pistas[consulta[0]])}")
        if self.pistas[consulta[0]].nombre == consulta[1].nombre:
            # Por alguna razón, comparar el objeto no es True,
            # no se si es por diferencias en las pistas que tienen o por algo de Python
            return consulta[1]
        else:
            return None


def abrir_personajes():
    lista = abrir_csv("personajes.csv")
    if lista != None:
        n = 0
        for linea in lista:
            nombre, tipo, o, s, p = linea.strip().split(",")
            lista[n] = Personaje(nombre, tipo, o, s, p)
            n += 1
        return lista
    else:
        return None
