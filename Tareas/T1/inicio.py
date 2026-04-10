import os
import random
import copy

from armas import abrir_armas, Arma
from habitaciones import abrir_habitaciones, Habitacion
from sospechosos import abrir_personajes, Personaje
from guardar_partida import cargar


def menu_inicio(estado_de_juego):
    limpiar_terminal()
    print("""
------------------------------
        MENU DE INICIO
------------------------------
¡Bienvenido a DCClue!

Opciones disponibles:
[1] Crear nueva partida
[2] Cargar partida existente

[0] Cerrar el programa
""")
    opcion = pedir_opcion_inicio()

    if opcion == "0":  # Salir del programa
        return "salir"

    elif opcion == "1":  # Crear nueva partida
        limpiar_terminal()
        estado_de_juego.partida_nueva()

        print("¡Haz empezado una nueva partida! ¿Cuál es tu nombre, detective?\n")
        nombre_jugador = pedir_nombre()  # Nombre jugador
        # Leer csv de armas, habitaciones y personajes
        listas = lectura_archivos_maestros()
        if listas == None:
            print("Saliendo del juego por falla en la lectura de los archivos maestros")
            return "salir"
        estado_de_juego.listas = copy.deepcopy(listas)

        personaje_jugador, verdad, personajes_con_pistas = reparticion_de_pistas(
            listas)  # Repartición de pistas

        # Escribir archivo pistas.csv
        escribir_archivo_pistas(personajes_con_pistas)

        estado_de_juego.nombre_usuario = nombre_jugador
        estado_de_juego.personaje_jugador = personaje_jugador
        estado_de_juego.verdad = verdad
        estado_de_juego.personajes_con_pistas = personajes_con_pistas

        return "dcclue"

    elif opcion == "2":  # Cargar partida
        estado_de_juego.partida_nueva()
        # Leer csv de armas, habitaciones y personajes
        listas = lectura_archivos_maestros()
        if listas == None:
            print("Saliendo del juego por falla en la lectura de los archivos maestros")
            return "salir"
        estado_de_juego.listas = copy.deepcopy(listas)

        print("Por favor ingresa el nombre de la partida que quieres cargar.")
        print("Recuerda que el nombre de la partida es tu nombre de usuario.")
        resultado = None
        while resultado == None:
            nombre_archivo = pedir_nombre()
            resultado = cargar(estado_de_juego, nombre_archivo)

        return "dcclue"


def limpiar_terminal():
    # Si está en Windows (nt) es cls, pero unix (linux/macos) es clear
    os.system("cls" if os.name == "nt" else "clear")


def pedir_nombre():
    permitido_str = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ12334567890"
    permitido = set(permitido_str)  # búsqueda es más rápida en set
    error = False
    while True:
        nombre_jugador = input()
        if len(nombre_jugador) <= 15:
            if len(nombre_jugador) > 0:
                for letra in nombre_jugador:
                    if letra not in permitido:
                        error = True
                        break
                if error:
                    print(
                        "Por favor use sólo letras y dígitos, sin espacios ni carácteres especiales...")
                    error = False
                    continue

                return nombre_jugador
        print("Por favor, ¡su nombre debe tener algún caracter pero no más de 15!")


def lectura_archivos_maestros():
    lista_de_armas = abrir_armas()
    lista_de_habitaciones = abrir_habitaciones()
    lista_de_personajes = abrir_personajes()
    if lista_de_armas == None or lista_de_habitaciones == None or lista_de_personajes == None:
        print("Error en la lectura de alguno de los archivos maestros.")
        return None
    else:
        return [lista_de_armas, lista_de_habitaciones, lista_de_personajes]


def pedir_opcion_inicio():
    while True:
        opcion = str(input("Seleccione una acción: "))
        if opcion in ["0", "1", "2"] and not None:
            return opcion
        print("Opción inválida, ¡intenta de nuevo!")


def seleccionar_personaje_jugador(lista_personajes):
    personaje_jugador = lista_personajes.pop(random.randint(0, 5))
    return (personaje_jugador, lista_personajes)


def seleccionar_verdad(listas):
    a = random.randint(0, 5)  # Arma Asesina
    b = random.randint(0, 5)  # Habitacion
    c = random.randint(0, 5)  # Personaje Culpable
    verdad = {"Arma": listas[0].pop(a), "Habitacion": listas[1].pop(
        b), "Personaje": listas[2].pop(c)}
    return (verdad, listas)


def reparticion_de_pistas(listas):
    listas1 = copy.deepcopy(listas)  # lista completa
    personaje_jugador, lista_sin_jugador = seleccionar_personaje_jugador(
        listas[2])
    verdad, listas_sin_verdad = seleccionar_verdad(listas1)

    personajes_con_pistas = list()
    for personaje in lista_sin_jugador:
        a = random.randint(0, len(listas_sin_verdad[0])-1)  # Personaje
        b = random.randint(0, len(listas_sin_verdad[0])-1)  # Arma
        c = random.randint(0, len(listas_sin_verdad[0])-1)  # Habitacion
        pistas = (listas_sin_verdad[2].pop(a), listas_sin_verdad[0].pop(
            b), listas_sin_verdad[1].pop(c))
        personaje.dar_pistas(pistas)
        personajes_con_pistas.append(personaje)

    return (personaje_jugador, verdad, personajes_con_pistas)


def escribir_archivo_pistas(personajes_con_pistas):
    lista_a_escribir = list()
    for personaje in personajes_con_pistas:
        nombre = personaje.nombre
        tipo = personaje.tipo
        p1 = personaje.pistas[0]
        p2 = personaje.pistas[1]
        p3 = personaje.pistas[2]
        lista_a_escribir.append(f"{nombre},{tipo},{p1},{p2},{p3}\n")
    with open(os.path.join("data", "pistas.csv"), "w") as archivo:
        archivo.write(
            "nombre_personaje,tipo_personaje,pista_personaje,pista_arma,pista_sala\n")
        archivo.writelines(lista_a_escribir)
