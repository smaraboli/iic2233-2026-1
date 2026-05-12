from inicio import limpiar_terminal


def menu_dcclue(estado_de_juego):
    limpiar_terminal()
    print("Tu personaje aleatorio ha sido escogido: " +
          str(estado_de_juego.personaje_jugador))
    print(f"""
--------------------------------
          MENU DCClue
--------------------------------

Jugador: {estado_de_juego.nombre_usuario}
Personaje: {estado_de_juego.personaje_jugador}
Habitacion: {estado_de_juego.habitacion}

[1] Tirar los dados
[2] Historial de consultas
[3] Guardar partida
[4] Adivinar Asesinato
[5] Mostrar Informacion

[0] Salir del juego

Seleccione una accion:
""")
    opcion = pedir_opcion_dcclue()
    if opcion == "1":
        estado_de_juego.n_rondas += 1
        return "turno"

    elif opcion == "2":
        return "historial"

    elif opcion == "3":
        return "guardar"

    elif opcion == "4":
        return "acusacion"

    elif opcion == "5":
        print("Mostrando información...")

        print("\nPersonajes:")
        mostrar(estado_de_juego, 2)

        print("\nArmas:")
        mostrar(estado_de_juego, 0)

        print("\nHabitaciones:")
        mostrar(estado_de_juego, 1)

        input("\nPresiona cualquier tecla para continuar...")
        return "dcclue"

    elif opcion == "0":
        return "salir"

    elif opcion == "/admin":
        print(estado_de_juego.verdad)
        input("Presione enter para continuar...")
        return "dcclue"


def pedir_opcion_dcclue():
    while True:
        opcion = input("> ")
        if opcion in [str(i) for i in range(6)] or opcion == "/admin":
            return opcion
        print("Opción inválida, intenta de nuevo.")


# Ejemplo de uso
# nombre = "nombre_usuario"
# habitacion = "DCContainer"

# while True:
#     menu_dcclue(nombre, habitacion)
#     opcion = pedir_opcion_dcclue()

#     if opcion == "1":
#         print("Tirando los dados...\n")
#     elif opcion == "2":
#         print("Mostrando historial...\n")
#     elif opcion == "3":
#         print("Guardando partida...\n")
#     elif opcion == "4":
#         print("Intentando adivinar...\n")
#     elif opcion == "5":
#         print("Mostrando información...\n")
#     elif opcion == "0":
#         print("Saliendo del juego...")
#         break
def mostrar(estado_de_juego, n):
    for personaje in estado_de_juego.listas[n]:
        print(personaje.nombre+", "+personaje.tipo)
