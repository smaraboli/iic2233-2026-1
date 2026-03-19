from dccolores import DCColores
from tablero import Tablero
import sys
from visualizador import tablero_a_texto

# Menú de Juego


def menu_de_juego(dccolores):
    print("¡Bienvenid@ a DCColores!")
    print("*** Seleciona un tablero ***")
    n = 1
    opciones = tuple()
    for tablero in dccolores.tableros:
        print("[" + str(n) + "] Tablero" + str(len(tablero.inicio)) +
              "x" + str(len(tablero.inicio[0])))
        n += 1
        opciones.append(n)

    print("[0] Salir del programa\n")
    opciones.append(0)

    print("Indique su opción: " + str(opciones))

    eleccion = int(input())

    while eleccion not in opciones:
        print("Por favor, indique una de las opciones disponibles: " + str(opciones))
        eleccion = int(input())

    if eleccion == 0:  # https://docs.python.org/3/library/sys.html
        print("¡Hasta luego!")
        sys.exit()

    # Menú de Acciones
    else:
        menu_de_acciones(dccolores, n)


def menu_de_acciones(dccolores, n):
    tablero_actual = dccolores.tableros[n-1]

    print("Tablero " + str(len(tablero_actual) +
          "x" + str(len(tablero_actual[0]))))

    print("Meta:")
    print(tablero_a_texto(tablero_actual.meta) + "\n")

    print("Estado Actual:")
    print(tablero_a_texto(tablero_actual.inicio) + "\n")

    print("Cambios: " + str(dccolores.cambios_actuales))

    if tablero_actual.validar_solucion(dccolores.cambios_actuales):
        print("¡Solución encontrada! ¡Felicidades!")
    else:
        print("Solución aún no encontrada.")

    print("*** Menú de Acciones ***\n\n")
    print("[1] Agregar cambio")
    print("[2] Deshacer cambio")
    print("[3] Encontrar solución")
    print("[4] Guardar cambios")
    print("[0] Volver al menú de Juego")

    print("Indique su opción (1,2,3,4,0)")
    opcion = int(input())
    while opcion not in [0, 1, 2, 3, 4]:
        print("Por favor, indique una de las opciones disponibles: (1,2,3,4,0)")
        opcion = int(input())

    if opcion == 0:
        menu_de_juego(dccolores)


dcc = DCColores()
menu_de_juego(dcc)
