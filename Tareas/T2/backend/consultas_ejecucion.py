from backend.nodo_ligado import NodoLigado
from typing import Generator
from utils import (HabitatObjeto, Juguete, JugueteHabitat, JugueteObjeto, JugueteRecurso,
                   ObjetoRecurso, PeriodoDia, RecursoRecurso)

from .consultas_archivos import hora_a_int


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


def por_aparecer(generador_juguete: Generator, Habitat: NodoLigado | None,
                 generador_juguete_habitat: Generator,
                 generador_periodo_dia: Generator, momento_dia: int = 0) -> Generator:
    pass


def habitat_creables(generador_juguete: Generator, generador_juguete_recurso: Generator,
                     generador_recurso_recurso: Generator, generador_objeto_recurso: Generator,
                     generador_habitat_objeto: Generator, Recurso: NodoLigado | None) -> Generator:
    # Como no se puede avanzar el tiempo,
    # los juguetes presentes solo nos sirven por sus afinidades
    lista_j = list(generador_juguete)
    lista_jr = list(generador_juguete_recurso)  # No sé para que lo dan...
    lista_rr = list(generador_recurso_recurso)
    lista_obj_rec = list(generador_objeto_recurso)

    # Afinidades
    afinidades_totales = set()
    for juguete in lista_j:
        # Recurso base
        for afinidad in juguete.afinidades:
            afinidades_totales.add(afinidad)

    # Inventario de recursos iniciales:
    inventario = {}
    recurso_actual = Recurso
    while recurso_actual is not None:
        inventario[recurso_actual.id] = recurso_actual.cantidad
        recurso_actual = recurso_actual.siguiente

    if inventario == {} or len(lista_obj_rec) == 0:
        return

    def obtener_recurso(inventario, id_recurso, cantidad, visitados):

        disponible = inventario.get(id_recurso, 0)

        if disponible >= cantidad:
            inventario[id_recurso] -= cantidad
            return True

        if id_recurso in visitados:
            return False

        visitados.append(id_recurso)

        inventario_backup = inventario.copy()

        for rr in lista_rr:
            if id_recurso == rr.id_recurso:
                if rr.id_afinidad not in afinidades_totales:
                    return False

                faltante = cantidad - inventario.get(id_recurso, 0)
                inventario[id_recurso] = 0
                for recurso in rr.recursos:
                    resultado = obtener_recurso(
                        inventario, recurso[0],
                        recurso[1] * faltante,
                        visitados)

                    if not resultado:
                        inventario.clear()
                        inventario.update(inventario_backup)
                        visitados.remove(id_recurso)
                        return False

                visitados.remove(id_recurso)
                return True

        visitados.remove(id_recurso)
        return False

    # De atrás hacia delante:
    for ho in generador_habitat_objeto:
        copia_inventario = inventario.copy()  # Para cada habitat
        # Recursos para cada objeto
        for objeto in ho.objetos:
            recursos = None
            for obj_rec in lista_obj_rec:
                if obj_rec.id_objeto == objeto[0]:
                    recursos = obj_rec.recursos
                    cantidad_objeto = objeto[1]
                    break

            if recursos is None:
                resultado_de_obtener = False
                break

            for recurso in recursos:
                resultado_de_obtener = obtener_recurso(
                    copia_inventario, recurso[0], cantidad_objeto * recurso[1], [])
                if not resultado_de_obtener:
                    break

            if not resultado_de_obtener:
                break

        if resultado_de_obtener:
            yield ho.id_habitat


def manejo_habitat(gen_juguete: Generator,
                   gen_juguete_habitat: Generator,
                   gen_habitat_objeto: Generator,
                   gen_objeto_recurso: Generator,
                   gen_recurso_recurso: Generator,
                   gen_periodo_dia: Generator,
                   tiempo_inicial: int = 0) -> Generator:
    pass
