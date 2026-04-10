from inicio import limpiar_terminal
from inicio import pedir_opcion_inicio


def menu_historial(estado_de_juego):
    limpiar_terminal()
    i = estado_de_juego.contador_historial
    print(f"""
--------------------------------
     HISTORIAL DE CONSULTAS
--------------------------------""")

    visualizar_historial(estado_de_juego.historial,
                         i)

    print(f"""
[1] Adelante
[2] Atrás

[0] Volver al menú de inicio

Seleccione una accion:
""")
    opcion = pedir_opcion_inicio()

    if opcion == "1":
        if i >= len(estado_de_juego.historial):
            return "historial"
        else:
            i += 3
            return "historial"

    elif opcion == "2":
        if i == 0:
            return "historial"
        else:
            i -= 3
            return "historial"

    elif opcion == "0":
        return "inicio"


def visualizar_historial(historial, i):

    print(
        f"\n--- Consultas {i+1} a {min(i+3, len(historial))} de {len(historial)} totales ---")

    for k in range(3):
        if i+k < len(historial):
            print(f"{i+k+1}) {historial[i+k]}")

    if i + 3 >= len(historial):
        print("\nNo hay más consultas.")
