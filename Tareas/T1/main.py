# Este será el archivo que se ejecutará para iniciar el juego
import os


def mostrar_menu():
    print("""
------------------------------
        MENÚ DE INICIO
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
            print("Opción inválida, intenta de nuevo.")
            return None
            
def limpiar_terminal():
    os.system("cls" if os.name == "nt" else "clear") # Si está en Windows (nt) es cls, pero unix (linux/macos) es clear

while True:
    limpiar_terminal()
    mostrar_menu()
    if pedir_opcion() == None:
        continue
    else:
        opcion = pedir_opcion()

if opcion == "0":
    pass

    


# Al inicio de una partida nomas:
# Repartición de pistas
# Selecionar 1 sospechoso, 1 arma, 1 ubicación
# Repartir el resto entre los otros 5 sospechosos
# Generar Archivo Pistas