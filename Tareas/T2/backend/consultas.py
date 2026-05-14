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
        if set(receta[0]for receta in habitat_objeto.objetos if receta[1] > 0) <= objetos_disponibles:
            # if receta[1] > 0
            yield habitat_objeto.id_habitat


def avanzar_produccion(generador_juguete_recurso: Generator,
                       generador_juguete_objeto: Generator,
                       JugueteProductor: NodoLigado | None,
                       objetos: set,
                       minutos: int = 1) -> Generator:
    lista_jr = list(generador_juguete_recurso)
    lista_jo = list(generador_juguete_objeto)
    lista_recursos = []
    juguete_actual = JugueteProductor
    while juguete_actual is not None:
        # print(juguete_actual.id)
        # Obteniendo datos recurso a generar
        cantidad = 0
        for jr in lista_jr:
            if jr.id_juguete == juguete_actual.id:
                id_recurso = jr.id_recurso
                minutos_espera = hora_a_int(jr.tiempo_espera)
                cantidad = jr.cantidad
                break
        # print(id_recurso)
        # Obteniendo favoritos y aplicando bonificación
        favoritos = set()
        for jo in lista_jo:
            if jo.id_juguete == juguete_actual.id:
                favoritos.add(jo.id_objeto)
        n_favoritos = len(favoritos & objetos)
        cantidad = int(cantidad * (1.1 ** n_favoritos))
        # print(cantidad)
        ciclos = (minutos + juguete_actual.tiempo_actual) // minutos_espera
        juguete_actual.tiempo_actual += minutos
        juguete_actual.tiempo_actual %= minutos_espera
        # print("Ciclos:", ciclos)
        if ciclos == 0:
            juguete_actual = juguete_actual.siguiente
            continue

        switch = False
        n = 0
        for lista in lista_recursos:
            if id_recurso == lista[0]:
                lista_recursos[n][1] += cantidad * ciclos
                switch = True
                break
            n += 1

        if not switch:
            lista_recursos.append([id_recurso, cantidad * ciclos])

        juguete_actual = juguete_actual.siguiente

    print("Lista Recursos:", lista_recursos)

    yield from ((a, b) for a, b in sorted(lista_recursos, key=lambda x: x[0]))


def crear_recursos(generador_juguete_recurso: Generator,
                   generador_juguete_objeto: Generator) -> Generator:
    lista_jr = list(generador_juguete_recurso)
    lista_jo = list(generador_juguete_objeto)
    tiempo = 0
    cabeza = None
    set_objetos = set()
    while True:
        valor = yield  # Valor recibido por send
        print("Valor", valor)
        if valor is None:
            valor = 1

        elif isinstance(valor, int):
            tiempo += valor
            resultado = tuple(avanzar_produccion((jr for jr in lista_jr),
                                                 (jo for jo in lista_jo),
                                                 cabeza, set_objetos, tiempo)
                              )
            print("Resultado:", resultado)
            yield resultado
            continue

        elif isinstance(valor, Juguete):
            if cabeza is None:
                cabeza = NodoLigado(valor.id_juguete, None)
                cabeza.tiempo_actual = 0
            else:
                nuevo = NodoLigado(valor.id_juguete, None)
                nuevo.tiempo_actual = 0
                cabeza.insertar(nuevo)

        elif isinstance(valor, set):
            set_objetos.update(valor)

        elif valor == "end":
            print("Cabeza:", cabeza)
            print("set_objetos", set_objetos)
            yield (cabeza, set_objetos)
            return


def agregar_recursos(recurso: NodoLigado | None, nuevos_recursos: tuple) -> object:
    for tupla in nuevos_recursos:

        if recurso is None:
            recurso = NodoLigado(tupla[0], None)
            recurso.cantidad = tupla[1]
            continue

        busqueda = recurso.buscar(tupla[0])

        if busqueda is None:
            nuevo_recurso = NodoLigado(tupla[0], None)
            nuevo_recurso.cantidad = tupla[1]
            recurso.insertar(nuevo_recurso)

        else:
            busqueda.cantidad += tupla[1]

    return recurso


def por_aparecer(generador_juguete: Generator, Habitat: NodoLigado | None, generador_juguete_habitat: Generator,
                 generador_periodo_dia: Generator, momento_dia: int = 0) -> Generator:
    pass


def habitat_creables(generador_juguete: Generator, generador_juguete_recurso: Generator,
                     generador_recurso_recurso: Generator, generador_objeto_recurso: Generator,
                     generador_habitat_objeto: Generator, Recurso: NodoLigado | None) -> Generator:
    # Como no se puede avanzar el tiempo, los juguetes presentes solo nos sirven por sus afinidades
    lista_j = list(generador_juguete)
    lista_jr = list(generador_juguete_recurso)
    lista_rr = list(generador_recurso_recurso)
    lista_obj_rec = list(generador_objeto_recurso)

    afinidades_totales = set()
    for juguete in lista_j:
        # Recurso base
        for afinidad in juguete.afinidades:
            afinidades_totales.add(afinidad)

    # De atrás hacia delante:
    for ho in generador_habitat_objeto:
        for objeto in ho.objetos:
            for obj_rec in lista_obj_rec:
                if obj_rec.id_objeto == objeto:
                    recursos = obj_rec.recursos
                    break
            for recurso in recursos:
                for rr in lista_rr:
                    pass

    recursos_disponibles = set()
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
