from armas import abrir_csv
from armas import ObjetoAbstracto

class Personaje(ObjetoAbstracto):
    def __init__(self, nombre, tipo, r_o, r_s, r_p):
        super().__init__(nombre, tipo)
        self.respuesta_oficina = r_o
        self.respuesta_sala = r_s
        self.respuesta_patio = r_p
        self.pistas = {"Personajes": set(), "Armas": set(), "Habitaciones": set()}
        self.ya_respondido = {"Personajes": set(), "Armas": set(), "Habitaciones": set()}
    
    def dar_pistas(self,pistas):
        self.pistas = pistas
        
    def agregar_pista(self, pista):
        for p in self.pistas:
            if pista[0]==p:
                self.pistas[p].add(pista[1])
                
    def responder_consulta(self,consulta):
        if self.pistas[consulta[0]] == consulta[1]:
            return consulta[1]
        else:
            return None
    

def abrir_personajes():
    lista = abrir_csv("personajes.csv")
    n = 0
    for linea in lista:
        nombre , tipo, o, s, p = linea.strip().split(",")
        lista[n] = Personaje(nombre, tipo, o, s, p)
        n += 1
    return lista