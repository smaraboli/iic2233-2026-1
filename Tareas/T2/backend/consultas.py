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


def hora_a_int(hora: str) -> int:
    hrs, mins = hora.strip().split(":")
    return int(hrs) * 60 + int(mins)


def int_a_hora(minutos: int) -> str:
    return f"{(minutos // 60):02d}:{(minutos % 60):02d}"


def ahora_es(generador_periodo_dia: Generator, minutos: int) -> tuple:
    periodos = list(generador_periodo_dia)
    total_dia = 0
    duraciones = []
    for p in periodos:
        d = hora_a_int(p.duracion)
        duraciones.append(d)
        total_dia += d

    dia_actual = minutos // total_dia
    minutos_restantes = minutos % total_dia
    hora_actual = int_a_hora(minutos_restantes)

    acumulado = 0
    for p, d in zip(periodos, duraciones):
        if acumulado + d > minutos_restantes:
            periodo_actual = p
            duracion_actual = d
            break
        acumulado += d

    hora_inicio_periodo_dia = int_a_hora(acumulado)
    hora_fin_periodo_dia = int_a_hora(acumulado + duracion_actual)

    return (dia_actual, hora_actual, periodo_actual.nombre,
            hora_inicio_periodo_dia, hora_fin_periodo_dia)


def recursos_a_partir_de_recurso(generador_recurso_recurso: Generator,
                                 id_recurso: int) -> Generator:
    # lista_maestra = []
    # for recurso_recurso in generador_recurso_recurso:
    #     for tupla in recurso_recurso.recursos:
    #         if tupla[0] == id_recurso:
    #             lista_maestra.append(
    #                 (recurso_recurso.id_recurso, [recurso_recurso.id_afinidad], tupla[1]))

    # yield from (((a[0], tuple(a[1]), a[2]) for a in lista_maestra))
    data = list(generador_recurso_recurso)
    visitados = set()

    def recursion(id_actual, afinidades):
        for recurso_recurso in data:
            for tupla in recurso_recurso.recursos:
                if tupla[0] == id_actual:
                    # Evitar duplicación
                    nuevo_id = recurso_recurso.id_recurso
                    if nuevo_id in visitados:
                        continue
                    visitados.add(nuevo_id)

                    # Añadir afinidades
                    nuevas_afinidades = afinidades + (tupla[1],)

                    resultado = (
                        recurso_recurso.id_recurso,
                        (nuevas_afinidades),
                        tupla[1]
                    )

                    yield resultado

                    yield from recursion(
                        recurso_recurso.id_recurso,
                        tuple(sorted(nuevas_afinidades))
                    )

    yield from recursion(id_recurso, ())


def juguetes_producen(generador_juguete_recurso: Generator, id_recurso: int) -> Generator:
    for juguete_recurso in generador_juguete_recurso:
        if juguete_recurso.id_recurso == id_recurso:
            yield juguete_recurso.id_juguete


def juguetes_productivos(generador_juguete_recurso: Generator,
                         minimo: float | None = None) -> Generator:
    if minimo is None:
        productividad_max = None
        mejores = []
        for juguete_recurso in generador_juguete_recurso:
            productividad = juguete_recurso.cantidad / \
                hora_a_int(juguete_recurso.tiempo_espera)
            if productividad_max is None or productividad > productividad_max:
                productividad_max = productividad
                mejores = [juguete_recurso.id_juguete]
            elif productividad == productividad_max:
                mejores.append(juguete_recurso.id_juguete)

        mejores = sorted(mejores)
        yield from (m for m in mejores)

    else:
        for juguete_recurso in generador_juguete_recurso:
            productividad = juguete_recurso.cantidad / \
                hora_a_int(juguete_recurso.tiempo_espera)
            if productividad > minimo:
                yield juguete_recurso.id_juguete


def habitats_de_interes(generador_juguete: Generator,
                        generador_juguete_habitat: Generator) -> Generator:
    lista_juguetes = {juguete.id_juguete for juguete in generador_juguete}
    habitats_ya_mostrados = set()
    for juguete_habitat in generador_juguete_habitat:
        if juguete_habitat.id_juguete not in lista_juguetes:
            if juguete_habitat.id_habitat not in habitats_ya_mostrados:
                habitats_ya_mostrados.add(juguete_habitat.id_habitat)
                yield juguete_habitat.id_habitat


def cadena_creacion(generador_juguete_recurso: Generator, generador_recurso_recurso: Generator,
                    id_recurso: int) -> dict:
    lista_juguete_recurso = list(generador_juguete_recurso)
    lista_recurso_recurso = list(generador_recurso_recurso)

    def busqueda(id_r):
        # Búsqueda de todos los juguetes que crean el recurso
        juguetes = tuple(
            juguete_recurso.id_juguete
            for juguete_recurso in lista_juguete_recurso
            if juguete_recurso.id_recurso == id_r
        )

        # Buscamos el primer recurso_recurso que tenga receta,
        # Si no tiene, devuelve None
        receta = next(
            (recurso_recurso
             for recurso_recurso in lista_recurso_recurso
             if recurso_recurso.id_recurso == id_r),
            None
        )

        if receta is None:  # Condición de término
            return {
                id_r: {
                    "recursos": {},
                    "juguetes": juguetes
                }
            }

        # Búsqueda de sub recursos
        dict_recursos = {}
        for sub_id, _ in receta.recursos:
            sub = busqueda(sub_id)
            dict_recursos[sub_id] = sub[sub_id]

        # Dict final
        return {
            id_r: {
                "recursos": dict_recursos,
                "juguetes": juguetes
            }
        }

    return busqueda(id_recurso)


def juguetes_a_aparecer(generador_juguete_habitat: Generator, generador_periodo_dia: Generator,
                        id_habitat: int, momento_dia: int = 0) -> Generator:
    pass


def juguetes_autosuficientes(generador_juguete: Generator,
                             generador_juguete_objeto: Generator,
                             generador_objeto_recurso: Generator,
                             generador_juguete_recurso: Generator,
                             generador_recurso_recurso: Generator) -> Generator:
    pass


def habitat_eventualmente_creables(generador_juguete: Generator,
                                   generador_juguete_recurso: Generator,
                                   generador_recurso_recurso: Generator,
                                   generador_objeto_recurso: Generator,
                                   generador_habitat_objeto: Generator) -> Generator:
    pass


def avanzar_produccion(generador_juguete_recurso: Generator,
                       generador_juguete_objeto: Generator,
                       JugueteProductor: NodoLigado | None,
                       objetos: set,
                       minutos: int = 1) -> Generator:
    pass


def crear_recursos(generador_juguete_recurso: Generator,
                   generador_juguete_objeto: Generator) -> Generator:
    pass


def agregar_recursos(recurso: NodoLigado | None, nuevos_recursos: tuple) -> object:
    pass


def por_aparecer(generador_juguete: Generator, Habitat: NodoLigado | None, generador_juguete_habitat: Generator,
                 generador_periodo_dia: Generator, momento_dia: int = 0) -> Generator:
    pass


def habitat_creables(generador_juguete: Generator, generador_juguete_recurso: Generator,
                     generador_recurso_recurso: Generator, generador_objeto_recurso: Generator,
                     generador_habitat_objeto: Generator, Recurso: NodoLigado | None) -> Generator:
    pass


def manejo_habitat(gen_juguete: Generator,
                   gen_juguete_habitat: Generator,
                   gen_habitat_objeto: Generator,
                   gen_objeto_recurso: Generator,
                   gen_recurso_recurso: Generator,
                   gen_periodo_dia: Generator,
                   tiempo_inicial: int = 0) -> Generator:
    pass


# Simulación

def simular(generador_juguete: Generator, generador_juguete_habitat: Generator,
            generador_habitat_objeto: Generator, generador_objeto_recurso: Generator,
            generador_recurso_recurso: Generator, generador_juguete_recurso: Generator,
            generador_juguete_objeto: Generator, generador_periodo_dia: Generator) -> Generator:
    pass
