from inicio import limpiar_terminal
from consultas import pedir_opcion_consultas

def menu_acusacion(estado_de_juego):
    limpiar_terminal()
    print(f"""
--------------------------------
            ACUSACION
--------------------------------

Realiza tu acusacion para finalizar el juego.

Acusacion:
- Sospechoso: {estado_de_juego.acusacion["Personaje"]}
- Arma: {estado_de_juego.acusacion["Arma"]}
- Habitacion: {estado_de_juego.acusacion["Habitacion"]}

[1] Elegir sospechoso
[2] Elegir arma
[3] Elegir habitacion
[4] Realizar acusacion

[5] Volver al menu anterior

Seleccione una accion:
""")
    opcion = pedir_opcion_consultas(6)
    
    if opcion == "1":
        print("Elige un sospechoso que acusar")
        n, opciones = mostrar(estado_de_juego, "Personajes", 2)
        opcion2 = pedir_opcion_consultas(n)
        estado_de_juego.acusacion["Personaje"] = opciones[int(opcion2)-1]
        return "acusacion"
    elif opcion == "2":
        print("Elige el arma que crees que se usó")
        n, opciones = mostrar(estado_de_juego, "Armas", 0)
        opcion2 = pedir_opcion_consultas(n)
        estado_de_juego.acusacion["Arma"] = opciones[int(opcion2)-1]
        return "acusacion"
    elif opcion == "3":
        print("Elige la habitación donde crees que ocurrió el crimen")
        n, opciones = mostrar(estado_de_juego, "Habitaciones", 1)
        opcion2 = pedir_opcion_consultas(n)
        estado_de_juego.acusacion["Habitacion"] = opciones[int(opcion2)-1]
        return "acusacion"
    elif opcion == "4":
        bool_1 = estado_de_juego.acusacion["Personaje"] == "Seleccione un personaje"
        bool_2 = estado_de_juego.acusacion["Arma"] == "Seleccione un arma"
        bool_3 = estado_de_juego.acusacion["Habitacion"] == "Selecciona una habitacion"
        if bool_1 or bool_2 or bool_3:
            print("Por favor complete su acusacion antes de realizarla.")
            input("\n Aprete cualquier tecla para continuar...")
            return "acusacion"
        
        else:
            return "resultados"    
        
    elif opcion == "5":
        return "dcclue"
    
def mostrar(estado_de_juego, llave, k):
    n = 1
    sospechosos = list(set(estado_de_juego.listas[k]) - estado_de_juego.personaje_jugador.pistas[llave])
    for sospechoso in sospechosos:
        print(f"[{n}] {sospechoso}")
        n+=1
    return (n,sospechosos)
    
def menu_resultados(estado_de_juego):
    limpiar_terminal()
    veredicto = comparar_acusacion_y_verdad(estado_de_juego)
    print(f"""
--------------------------------
     RESULTADOS DE PARTIDA
--------------------------------

Has {veredicto[0]}

Mira como hiciste con tus acusaciones:
Personaje: {veredicto[1]}
Arma: {veredicto[2]}
Habitacion: {veredicto[3]}

[1] Historial de consultas

[0] Volver al Menú de inicio

Seleccione una accion:
""")
    opcion = pedir_opcion_consultas(2)
    if opcion == "1":
        print("ahh historial de consultas aun no hecho")
    elif opcion == "0":
        return "inicio"

def comparar_acusacion_y_verdad(estado_de_juego):
    bool_1 = estado_de_juego.acusacion["Personaje"] == estado_de_juego.verdad["Personaje"]
    bool_2 = estado_de_juego.acusacion["Arma"] == estado_de_juego.verdad["Arma"]
    bool_3 = estado_de_juego.acusacion["Habitacion"] == estado_de_juego.verdad["Habitacion"]
    
    if bool_1 and bool_2 and bool_3:
        veredicto = "ganado"
    else:
        veredicto = "perdido"
    return (veredicto, (estado_de_juego.acusacion["Personaje"], estado_de_juego.verdad["Personaje"]), (estado_de_juego.acusacion["Arma"], estado_de_juego.verdad["Arma"]), (estado_de_juego.acusacion["Habitacion"], estado_de_juego.verdad["Habitacion"]))
    