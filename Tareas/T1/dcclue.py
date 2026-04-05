from inicio import limpiar_terminal
def menu_dcclue(nombre_usuario, personaje_jugador, habitacion):
    limpiar_terminal()
    print(f"""
--------------------------------
          MENU DCClue
--------------------------------

Jugador: {nombre_usuario}
Personaje: {personaje_jugador}
Habitacion: {habitacion}

[1] Tirar los dados
[2] Historial de consultas
[3] Guardar partida
[4] Adivinar Asesinato
[5] Mostrar Informacion

[0] Salir del juego

Seleccione una accion:
""")
    opcion = pedir_opcion_dcclue()
    return "salir"
    if opcion == "1":
        print("Tirando los dados...\n")
    elif opcion == "2":
        print("Mostrando historial...\n")
    elif opcion == "3":
        print("Guardando partida...\n")
    elif opcion == "4":
        print("Intentando adivinar...\n")
    elif opcion == "5":
        print("Mostrando información...\n")
    elif opcion == "0":
        print("Saliendo del juego...")

def pedir_opcion_dcclue():
    while True:
        opcion = input("> ")
        if opcion in [str(i) for i in range(6)]:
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