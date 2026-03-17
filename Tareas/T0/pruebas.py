import copy


def cambio_color(tablero_actual, x, y):
    tablero_actualizado = copy.deepcopy(tablero_actual)
    for eje_1 in [x-1, x, x+1]:
        if eje_1 in [0, len(tablero_actual)]:
            for eje_2 in [y-1, y, y+1]:
                if eje_2 in [0, len(tablero_actual[0])]:
                    tablero_actualizado[eje_1][eje_2] = (
                        tablero_actual[eje_1][eje_2])*(-1)
                else:
                    continue
        else:
            continue
    return tablero_actualizado


prueba = [[1, 1], [1, 1]]

print("Tablero Inicial:", prueba)
print("Tablero Actualizado:", cambio_color(prueba, 1, 1))
