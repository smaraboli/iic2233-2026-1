# Este será el archivo que se ejecutará para iniciar el juego
import os
import sys
import random
import copy


from inicio import menu_inicio
from dcclue import menu_dcclue

class Estado_De_Juego:
    def __init__(self, usuario, personaje, habitacion):
        self.nombre_usuario = usuario
        self.personaje_jugador = personaje
        self.habitacion = habitacion

menus = {"inicio":menu_inicio, "dcclue":menu_dcclue, "salir":sys.exit}
estado = "inicio"
estado_de_juego = Estado_De_Juego(None,None,None)
while estado:
    estado = menus[estado]()