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

    print("Indique su opción (1,2,3,4,0) ")
    opcion = int(input())
    while opcion not in [0, 1, 2, 3, 4]:
        print("Por favor, indique una de las opciones disponibles: (1,2,3,4,0) ")
        opcion = int(input())

    # Menú de Juego
    if opcion == 0:
        menu_de_juego(dccolores)

    elif opcion == 1:
        print("Por favor indique la primera y segunda coordenada en orden:")
        x = int(input("Coordenada de fila (x): "))
        y = int(input("Coordenada de columna (y): "))
        while x not in range(len(tablero_actual)) or y not in range(len(tablero_actual[0])):
            print("Por favor indique coordenadas en el rango permitido.")
            x = int(input("Coordenada de fila (x): "))
            y = int(input("Coordenada de columna (y): "))
        dccolores.cambios_actuales.append((x, y))
        tablero_actual.cambiar_color(tablero_actual.inicio, x, y)
        menu_de_acciones(dccolores, n)

    elif opcion == 2:
        cambio = dccolores.cambios_actuales.pop()
        tablero_actual.cambiar_color(
            tablero_actual.inicio, cambio[0], cambio[1])  # Retrocede el cambio
        menu_de_acciones(dccolores, n)

    elif opcion == 3:
        print("Indique un límite de cambios: ")
        limite = int(input())
        solucion = tablero_actual.encontrar_solucion(
            dccolores.cambios_actuales, limite)
        if solucion != []:
            solucion_optimizada = tablero_actual.optimizar_solucion(solucion)
            print("Fue posible encontrar una solución")
            dccolores.cambios_actuales = solucion_optimizada
            # Me hace ruido como he tratado inicio y actual hasta ahora
            tablero_actual.aplicar_cambios(
                solucion_optimizada, tablero_actual.inicio)
            menu_de_acciones(dccolores, n)

    elif opcion == 4:
        print("Indique un nombre de archivo: ")
        nombre = str(input())
        dccolores.guardar_cambios(nombre)


dcc = DCColores()
menu_de_juego(dcc)
