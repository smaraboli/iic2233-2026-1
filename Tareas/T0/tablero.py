import copy


class Tablero:
    def __init__(self, inicio: list[list[int]],
                 meta: list[list[int]]) -> None:
        self.inicio = inicio
        self.meta = meta

    def cambiar_color(self, tablero_actual: list[list[int]],
                      x: int, y: int) -> list[list[int]]:
        # https://docs.python.org/3/library/copy.html
        for eje_1 in [x-1, x, x+1]:
            if eje_1 in [0, len(tablero_actual)-1]:
                for eje_2 in [y-1, y, y+1]:
                    if eje_2 in [0, len(tablero_actual[0]-1)]:
                        tablero_actual[eje_1][eje_2] = tablero_actual[eje_1][eje_2] * \
                            (-1)
                    else:
                        continue
            else:
                continue
        return tablero_actual

    def aplicar_cambios(self, cambios: list[list[int]]) -> list[list[int]]:
        tablero_cambiado = copy.deepcopy(self.inicio)
        for (eje_1, eje_2) in cambios:
            self.cambiar_color(tablero_cambiado, eje_1, eje_2)
        return tablero_cambiado

    def validar_solucion(self, cambios: list[tuple[int]]) -> bool:
        return self.aplicar_cambios(cambios) == self.meta

    def encontrar_solucion(self, cambios: list[tuple[int]],
                           cambios_adicionales: int) -> list[tuple[int]]:
        pass

    def optimizar_solucion(self, cambios: list[tuple[int]]) -> list[tuple[int]]:
        pass
