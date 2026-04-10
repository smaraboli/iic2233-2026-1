# Este será el archivo que se ejecutará para iniciar el juego
from inicio import menu_inicio
from dcclue import menu_dcclue
from turno import menu_turno
from menu_habitacion import menu_habitacion
from consultas import menu_consultas
from pistas import menu_pistas
from acusacion import menu_acusacion, menu_resultados
from historial_de_consultas import menu_historial
from guardar_partida import guardar


class Estado_De_Juego:
    def __init__(self):
        self.nombre_usuario = None
        self.personaje_jugador = None
        self.verdad = None
        self.listas = None
        self.personajes_con_pistas = None
        self.habitacion = None
        self.sospechoso_a_consultar = "Seleccione un sospechoso"
        self.arma_a_consultar = "Seleccione un arma"
        self.acusacion = {"Personaje": "Seleccione un personaje",
                          "Arma": "Seleccione un arma",
                          "Habitacion": "Seleccione una habitacion"}
        self.historial = list()
        self.contador_historial = 0
        self.n_rondas = 0

    def partida_nueva(self):  # Al crear una nueva partida se inicia desde cero
        self.nombre_usuario = None
        self.personaje_jugador = None
        self.verdad = None
        self.listas = None
        self.personajes_con_pistas = None
        self.habitacion = None
        self.sospechoso_a_consultar = "Seleccione un sospechoso"
        self.arma_a_consultar = "Seleccione un arma"
        self.acusacion = {"Personaje": "Seleccione un personaje",
                          "Arma": "Seleccione un arma",
                          "Habitacion": "Seleccione una habitacion"}
        self.historial = list()
        self.contador_historial = 0
        self.n_rondas = 0


def salir_del_juego(estado_de_juego):
    print("Saliendo del juego...")
    return None


menus = {"inicio": menu_inicio,
         "dcclue": menu_dcclue,
         "salir": salir_del_juego,
         "turno": menu_turno,
         "habitacion": menu_habitacion,
         "consultas": menu_consultas,
         "pistas": menu_pistas,
         "acusacion": menu_acusacion,
         "resultados": menu_resultados,
         "historial": menu_historial,
         "guardar": guardar}

# if name == __main__:

estado = "inicio"
estado_de_juego = Estado_De_Juego()
while estado:
    estado = menus[estado](estado_de_juego)
