import random
import copy

from inicio import limpiar_terminal

def menu_turno(estado_de_juego):
    limpiar_terminal()
    dado1, dado2 = lanzar_dados()
    estado_de_juego.listas[1] = asignacion_de_habitaciones(estado_de_juego.listas[1],
        estado_de_juego.personajes_con_pistas) # Asignación de habitaciones
    print(f"""
--------------------------------
             TURNO
--------------------------------
Resultado Dados: ({dado1}) y ({dado2})

Acciones disponibles:
[1] Mover a habitación ({dado1}) {estado_de_juego.listas[1][dado1-1]}
[2] Mover a habitación ({dado2}) {estado_de_juego.listas[1][dado2-1]}

[0] Volver a Menú DCClue

Seleccione una accion:
""")
    opcion = pedir_opcion_turno()
    
    
    if opcion == "0":
        return "dcclue"
    elif opcion == "1":
        estado_de_juego.habitacion = estado_de_juego.listas[1][dado1-1]
        return "habitacion"
    elif opcion == "2":
        estado_de_juego.habitacion = estado_de_juego.listas[1][dado2-1]
        return "habitacion"
    
    
    
def lanzar_dados():
    return (random.randint(1,6), random.randint(1,6))

def pedir_opcion_turno():
    while True:
        opcion = str(input("> "))
        if opcion in ["0", "1", "2"] and not None:
            return opcion
        print("Opción inválida, ¡intenta de nuevo!")
        
def asignacion_de_habitaciones(lista_habitaciones, lista_personajes):
    lista_personajes2 = copy.deepcopy(lista_personajes)
    for habitacion in lista_habitaciones:
        if len(lista_personajes2)>0:
            a = random.randint(0,len(lista_personajes2)-1)
            habitacion.personas = lista_personajes2.pop(a)
        else:
            habitacion.personas = "Nadie"
    return lista_habitaciones