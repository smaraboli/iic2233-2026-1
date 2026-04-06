from inicio import limpiar_terminal
def menu_pistas(estado_de_juego):
    limpiar_terminal()
    pistas_obtenidas = len(estado_de_juego.personaje_jugador.pistas["Personajes"])+len(estado_de_juego.personaje_jugador.pistas["Armas"])+len(estado_de_juego.personaje_jugador.pistas["Habitaciones"])
    pistas_totales = len(estado_de_juego.listas[0])+len(estado_de_juego.listas[1])+len(estado_de_juego.listas[2])-3
    print(estado_de_juego.listas[0])
    print(estado_de_juego.listas[1])
    print(estado_de_juego.listas[2])
    print(f"""
--------------------------------
             PISTAS
--------------------------------
Pistas obtenidas: {pistas_obtenidas}/{pistas_totales}

[1] Mostrar inocentes
[2] Mostrar armas sin uso
[3] Mostrar habitaciones descartadas
[0] Volver al menú anterior

Seleccione una accion:
""")
    opcion = pedir_opcion_pistas()
    
    if opcion == "1":
        pass
    elif opcion == "2":
        pass
    elif opcion == "3":
        pass
    elif opcion == "0":
        return "habitacion"
    
    

def pedir_opcion_pistas():
    while True:
        opcion = input("> ")
        if opcion in [str(i) for i in range(4)]:
            return opcion
        print("Opción inválida, intenta de nuevo.")
        
