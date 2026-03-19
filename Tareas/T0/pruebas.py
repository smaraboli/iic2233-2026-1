# import copy


# def cambio_color(tablero_actual, x, y):
#     tablero_actualizado = copy.deepcopy(tablero_actual)
#     for eje_1 in [x-1, x, x+1]:
#         if eje_1 in [0, len(tablero_actual)-1]:
#             for eje_2 in [y-1, y, y+1]:
#                 if eje_2 in [0, len(tablero_actual[0])-1]:
#                     tablero_actualizado[eje_1][eje_2] = (
#                         tablero_actual[eje_1][eje_2])*(-1)
#                 else:
#                     continue
#         else:
#             continue
#     return tablero_actualizado


# def actualizar_tablero(cambios):
#     for (x, y) in cambios:
#         print("aaa")
#         print(x, y)


# # prueba = [[1, 1], [1, 1]]
# prueba2 = [(1, 1), (0, 0)]

# print("Tablero Inicial:", prueba2)
# print("Tablero Actualizado:", actualizar_tablero(prueba2))

a = ["N M\n"]
print(a.pop(0).strip().split(" "))
