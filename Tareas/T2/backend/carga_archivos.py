from backend.nodo_ligado import NodoLigado
from typing import Generator
from utils import (HabitatObjeto, Juguete, JugueteHabitat, JugueteObjeto, JugueteRecurso,
                   ObjetoRecurso, PeriodoDia, RecursoRecurso)


def cargar_juguete(path: str) -> Generator[Juguete, None, None]:
    with open(path, "r", encoding="utf8") as archivo:
        for linea in archivo:
            id_juguete, nombre, afinidades, sprite = linea.strip().split(",")
            yield Juguete(int(id_juguete), nombre,
                          tuple(
                              int(afinidad) for afinidad in afinidades.strip().split(";")), sprite)


def cargar_juguete_habitat(path: str) -> Generator[JugueteHabitat, None, None]:
    with open(path, "r", encoding="utf8") as archivo:
        for linea in archivo:
            id_juguete, id_habitat, tiempo_espera, ids_periodo_dia = linea.strip().split(",")
            yield JugueteHabitat(int(id_juguete), int(id_habitat),
                                 tiempo_espera, tuple(
                                     int(i) for i in ids_periodo_dia.strip().split(";")))


def cargar_habitat_objeto(path: str) -> Generator[HabitatObjeto, None, None]:
    with open(path, "r", encoding="utf8") as archivo:
        for linea in archivo:
            id_habitat, objetos = linea.strip().split(",")
            objetos = objetos.strip().split(";")
            objetos = list(map(lambda x: x.strip().split(":"), objetos))
            yield HabitatObjeto(int(id_habitat), tuple(
                tuple(
                    int(a) if a != "" else 0 for a in objeto
                    # que pasa si hay más de XX objetos?
                    + ["0"])[:2] for objeto in objetos))


def cargar_objeto_recurso(path: str) -> Generator[ObjetoRecurso, None, None]:
    with open(path, "r", encoding="utf8") as archivo:
        for linea in archivo:
            id_objeto, recursos = linea.strip().split(",")
            recursos = recursos.strip().split(";")
            recursos = list(map(lambda x: x.strip().split(":"), recursos))
            yield ObjetoRecurso(int(id_objeto), tuple(
                tuple(
                    int(a) if a != "" else 0 for a in recurso
                    + ["0"])[:2] for recurso in recursos))


def cargar_recurso_recurso(path: str) -> Generator[RecursoRecurso, None, None]:
    with open(path, "r", encoding="utf8") as archivo:
        for linea in archivo:
            id_recurso, recursos, id_afinidad = linea.strip().split(",")
            recursos = recursos.strip().split(";")
            recursos = list(map(lambda x: x.strip().split(":"), recursos))
            yield RecursoRecurso(int(id_recurso),
                                 tuple(tuple(
                                     int(a) if a != "" else 0 for a in recurso
                                     + ["0"])[:2] for recurso in recursos),
                                 int(id_afinidad))


def cargar_juguete_recurso(path: str) -> Generator[JugueteRecurso, None, None]:
    with open(path, "r", encoding="utf8") as archivo:
        for linea in archivo:
            id_juguete, id_recurso, tiempo_espera, cantidad = linea.strip().split(",")
            yield JugueteRecurso(int(id_juguete), int(id_recurso), tiempo_espera, int(cantidad))


def cargar_juguete_objeto(path: str) -> Generator[JugueteObjeto, None, None]:
    with open(path, "r", encoding="utf8") as archivo:
        for linea in archivo:
            id_juguete, id_objeto = linea.strip().split(",")
            yield JugueteObjeto(int(id_juguete), int(id_objeto))


def cargar_periodo_dia(path: str) -> Generator[PeriodoDia, None, None]:
    with open(path, "r", encoding="utf8") as archivo:
        for linea in archivo:
            id_periodo_dia, nombre, duracion = linea.strip().split(",")
            yield PeriodoDia(int(id_periodo_dia), nombre, duracion)
