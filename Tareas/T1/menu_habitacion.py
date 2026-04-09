import random

from inicio import limpiar_terminal

def menu_habitacion(estado_de_juego):
    limpiar_terminal()
    print(f"""
--------------------------------
           HABITACION
--------------------------------
Te encuentras en la habitacion {estado_de_juego.habitacion}
¡{estado_de_juego.habitacion.personas} está en la habitacion actual!

Acciones disponibles:
[1] Hacer una consulta al sospechoso
[2] Ver pistas

[0] Volver a Menú DCClue

""")
    if estado_de_juego.habitacion.pasaje_secreto != "-":
        print(f"""
[3] Usar pasaje secreto -> {estado_de_juego.habitacion.pasaje_secreto}
""")
        opcion = pedir_opcion_habitacion_pasaje()
    else:
        opcion = pedir_opcion_habitacion()
        
    if opcion == "0":
        return "dcclue"
    
    elif opcion == "1":
        if estado_de_juego.habitacion.personas != "Nadie":
            return "consultas"
        else:
            print("Intentas consultar a Nadie, pero no responde...") # Broma de La Odisea :D
            return "habitacion"
    
    elif opcion == "2":
        return "pistas"

    elif opcion == "3":
        print(type(estado_de_juego.habitacion))
        for h in estado_de_juego.listas[1]:
            if h.nombre == estado_de_juego.habitacion.pasaje_secreto:
                estado_de_juego.habitacion = h
                break
        return "habitacion"

def pedir_opcion_habitacion():
    while True:
        opcion = str(input("> "))
        if opcion in ["0", "1", "2"] and not None:
            return opcion
        print("Opción inválida, ¡intenta de nuevo!")

def pedir_opcion_habitacion_pasaje():
    while True:
        opcion = str(input("> "))
        if opcion in ["0", "1", "2", "3"] and not None:
            return opcion
        print("Opción inválida, ¡intenta de nuevo!")

        