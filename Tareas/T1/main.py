# Este será el archivo que se ejecutará para iniciar el juego
import os
from armas import abrir_armas
from habitaciones import abrir_habitaciones
from sospechosos import abrir_personajes


def mostrar_menu():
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

def pedir_opcion():
    while True:
        opcion = str(input("Seleccione una acción: "))
        if opcion in ["0", "1", "2"]:
            return opcion
        else:
            return None
            
def limpiar_terminal():
    os.system("cls" if os.name == "nt" else "clear") # Si está en Windows (nt) es cls, pero unix (linux/macos) es clear

error = False

while True:
    limpiar_terminal()
    mostrar_menu()
    if error: # Para opciones no válidas
        print("Opción inválida, ¡intenta de nuevo!")
        error = False
    opcion = pedir_opcion()
    if opcion == None:
        error = True
        continue
    if opcion == "0": # Salir del programa
        break
    elif opcion == "1": # Crear nueva partida
        lista_de_armas = abrir_armas()
        lista_de_habitaciones = abrir_habitaciones()
        lista_de_personajes = abrir_personajes()
        print(lista_de_armas)
        print(lista_de_habitaciones)
        print(lista_de_personajes)
        # Al inicio de una partida nomas:
        # Repartición de pistas
        # Selecionar 1 sospechoso, 1 arma, 1 ubicación
        # Repartir el resto entre los otros 5 sospechosos
        # Generar Archivo Pistas
        break
    elif opcion == "2": # Cargar partida
        pass
