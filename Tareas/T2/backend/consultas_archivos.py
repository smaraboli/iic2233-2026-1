from backend.nodo_ligado import NodoLigado
from typing import Generator
from utils import (HabitatObjeto, Juguete, JugueteHabitat, JugueteObjeto, JugueteRecurso,
                   ObjetoRecurso, PeriodoDia, RecursoRecurso)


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
    lista_rr = list(generador_recurso_recurso)

    afinidades = {id_recurso: 0}
    cantidades = {id_recurso: 1}
    recursos_disponibles = {id_recurso}
    cambio = True
    while cambio:
        cambio = False
        for rr in lista_rr:
            if set(receta[0] for receta in rr.recursos) <= recursos_disponibles:
                if rr.id_recurso not in recursos_disponibles:
                    recursos_disponibles.add(rr.id_recurso)
                    cambio = True

                    # Acumulando afinidades de los recursos necesarios
                    afinidades_totales = []
                    for recurso, _ in rr.recursos:
                        if recurso != id_recurso:
                            afinidades_totales.extend(afinidades[recurso])

                    afinidades_totales.append(rr.id_afinidad)
                    afinidades[rr.id_recurso] = tuple(
                        sorted(set(afinidades_totales)))

                    # Cantidad necesaria
                    total = 0
                    for recurso, cantidad in rr.recursos:
                        total += (cantidades[recurso] * cantidad)
                    cantidades[rr.id_recurso] = total
    resultados = []
    for recurso in recursos_disponibles:
        if recurso != id_recurso:
            resultados.append(
                (recurso, afinidades[recurso], cantidades[recurso]))

    yield from sorted(resultados, key=lambda x: x[0])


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
    lista_juguete_habitat = list(generador_juguete_habitat)
    lista_periodo_dia = list(generador_periodo_dia)

    lista_maestra = []

    duraciones = []
    for periodo_dia in lista_periodo_dia:
        duraciones.append(hora_a_int(periodo_dia.duracion))
    duracion_dia = sum(duraciones)

    for juguete_habitat in lista_juguete_habitat:
        if juguete_habitat.id_habitat == id_habitat:
            minutos_restantes = (
                momento_dia + hora_a_int(juguete_habitat.tiempo_espera)) % duracion_dia

            acumulado = 0
            id_periodo_aparicion = "nada"
            for p, d in zip(lista_periodo_dia, duraciones):
                if acumulado + d > minutos_restantes:
                    id_periodo_aparicion = p.id_periodo_dia
                    break
                acumulado += d

            if id_periodo_aparicion in juguete_habitat.ids_periodo_dia:
                # Periodo es válido
                lista_maestra.append(
                    (juguete_habitat.id_juguete, hora_a_int(juguete_habitat.tiempo_espera)))

            else:
                # Encontramos el siguiente periodo válido
                listo = False
                for id_periodo in sorted(juguete_habitat.ids_periodo_dia):
                    if id_periodo > id_periodo_aparicion:
                        # Mismo dia
                        id_periodo_aparicion = id_periodo
                        listo = True
                        break

                if listo:  # Mismo dia
                    n = 0
                    for periodo_dia in lista_periodo_dia:
                        if id_periodo_aparicion == periodo_dia.id_periodo_dia:
                            break
                        n += 1

                    nuevo_tiempo = sum(
                        duraciones[:n+1]) - (momento_dia % duracion_dia)
                    lista_maestra.append(
                        (juguete_habitat.id_juguete, nuevo_tiempo))

                else:
                    # Dia siguiente
                    id_periodo_aparicion = sorted(
                        juguete_habitat.ids_periodo_dia)[0]

                    n = 0
                    for periodo_dia in lista_periodo_dia:
                        if id_periodo_aparicion == periodo_dia.id_periodo:
                            break
                        n += 1
                    nuevo_tiempo = duracion_dia + \
                        sum(duraciones[:n+1]) - (momento_dia % duracion_dia)
                    lista_maestra.append(
                        (juguete_habitat.id_juguete, nuevo_tiempo))

    yield from sorted(lista_maestra, key=lambda x: (x[1], x[0]))


def juguetes_autosuficientes(generador_juguete: Generator,
                             generador_juguete_objeto: Generator,
                             generador_objeto_recurso: Generator,
                             generador_juguete_recurso: Generator,
                             generador_recurso_recurso: Generator) -> Generator:
    lista_jo = list(generador_juguete_objeto)
    lista_obj_rec = list(generador_objeto_recurso)
    lista_jr = list(generador_juguete_recurso)
    lista_rr = list(generador_recurso_recurso)
    resultado = []
    for juguete in generador_juguete:
        # Recurso base
        recurso_base = None  # Por si acaso
        for jr in lista_jr:
            if jr.id_juguete == juguete.id_juguete:
                recurso_base = jr.id_recurso
                break

        if recurso_base is None:
            continue

        # Recursos posibles a partir del base:
        recursos_disponibles = {recurso_base}
        cambio = True
        while cambio:
            cambio = False
            for rr in lista_rr:
                if rr.id_afinidad in juguete.afinidades:
                    if set(receta[0] for receta in rr.recursos) <= recursos_disponibles:
                        if rr.id_recurso not in recursos_disponibles:
                            recursos_disponibles.add(rr.id_recurso)
                            cambio = True

        # Encontramos favoritos
        objetos_favoritos = []
        for jo in lista_jo:
            if jo.id_juguete == juguete.id_juguete:
                objetos_favoritos.append(jo.id_objeto)

        recursos_favorito = []  # Por si acaso
        for favorito in objetos_favoritos:
            # Recursos para fabricar objeto
            for obj_rec in lista_obj_rec:
                if obj_rec.id_objeto == favorito:
                    # tuplas (id_recurso, cantidad)
                    recursos_favorito = obj_rec.recursos
                    break
            if set(recurso[0] for recurso in recursos_favorito) <= recursos_disponibles:
                resultado.append(juguete.id_juguete)
                break

    yield from sorted(resultado)


def habitat_eventualmente_creables(generador_juguete: Generator,
                                   generador_juguete_recurso: Generator,
                                   generador_recurso_recurso: Generator,
                                   generador_objeto_recurso: Generator,
                                   generador_habitat_objeto: Generator) -> Generator:
    lista_j = list(generador_juguete)
    lista_jr = list(generador_juguete_recurso)
    lista_rr = list(generador_recurso_recurso)
    lista_obj_rec = list(generador_objeto_recurso)
    lista_ho = list(generador_habitat_objeto)
    # Recursos base
    recursos_base = set()
    afinidades_totales = set()
    for juguete in lista_j:
        # Recurso base
        for afinidad in juguete.afinidades:
            afinidades_totales.add(afinidad)
        for jr in lista_jr:
            if jr.id_juguete == juguete.id_juguete:
                recursos_base.add(jr.id_recurso)
                break
    # print("Afinidades:" + str(afinidades_totales))

    # Recursos posibles
    recursos_disponibles = set(recursos_base)
    cambio = True
    while cambio:
        cambio = False
        for rr in lista_rr:
            # print("Intentando:", rr.id_recurso)
            # print("Afinidad:", rr.id_afinidad)
            # print("Ingredientes:", rr.recursos)
            # print("Disponibles:", recursos_disponibles)
            if rr.id_afinidad in afinidades_totales:
                if set(receta[0] for receta in rr.recursos) <= recursos_disponibles:
                    if rr.id_recurso not in recursos_disponibles:
                        recursos_disponibles.add(rr.id_recurso)
                        cambio = True

    # print("Recursos", recursos_disponibles)
    # Objetos posibles
    objetos_disponibles = set()
    for objeto_recurso in lista_obj_rec:
        if set(receta[0] for receta in objeto_recurso.recursos) <= recursos_disponibles:
            objetos_disponibles.add(objeto_recurso.id_objeto)

    # print("Objetos", objetos_disponibles)
    # Habitats posibles
    # n = 0
    for habitat_objeto in lista_ho:
        # print("Recurso Habitat", habitat_objeto.objetos)
        # print(n)
        # n += 1
        if set(receta[0] for receta in habitat_objeto.objetos if receta[1] > 0) <= \
                objetos_disponibles:
            # if receta[1] > 0
            yield habitat_objeto.id_habitat
