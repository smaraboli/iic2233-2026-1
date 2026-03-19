import copy


class Tablero:
    def __init__(self, inicio: list[list[int]],
                 meta: list[list[int]]) -> None:
        self.inicio = inicio
        self.meta = meta

    def cambiar_color(self, tablero_actual: list[list[int]],
                      x: int, y: int) -> list[list[int]]:
        # https://docs.python.org/3/library/copy.html
        # Nótese que en el caso de ingresar una coordenada que no se encuentre en el tablero,
        # igual podría llegar a afectar este (ej. tablero 2x2 e ingresar x = 2, y = 2 afecta el espacio (1,1))
        if tablero_actual[x][y] != 0:  # La celda a cambiar tiene que poder cambiar de color
            for eje_1 in [x-1, x, x+1]:
                if eje_1 in range(len(tablero_actual)):
                    for eje_2 in [y-1, y, y+1]:
                        if eje_2 in range(len(tablero_actual[0])):
                            tablero_actual[eje_1][eje_2] = tablero_actual[eje_1][eje_2] * \
                                (-1)
                        else:
                            continue
                else:
                    continue
        return tablero_actual

    def aplicar_cambios(self, cambios: list[tuple[int]]) -> list[list[int]]:
        tablero_cambiado = copy.deepcopy(self.inicio)
        for (eje_1, eje_2) in cambios:
            self.cambiar_color(tablero_cambiado, eje_1, eje_2)
        return tablero_cambiado

    def validar_solucion(self, cambios: list[tuple[int]]) -> bool:
        return self.aplicar_cambios(cambios) == self.meta

    def encontrar_solucion(self, cambios: list[tuple[int]],
                           cambios_adicionales: int) -> list[tuple[int]]:
        # Encontré esta explicación de backtracking: https://www.geeksforgeeks.org/dsa/introduction-to-backtracking-2/
        # No es tal vez lo que habría intentado yo (habría intentado ir desde la meta hacia el estado inicial),
        # pero suena simple, como prueba y error.
        # Me equivoqué, no es simple, no pude descifrarlo.

        if self.validar_solucion(cambios):  # Ver si los cambios ya solucionan
            return cambios

        cambios_totales = copy.deepcopy(cambios)
        profundidad = 0
        contador = 0
        # Método 1
        # for n in range(len(self.inicio)):
        #     for m in range(len(self.inicio)):
        #         for i in cambios_totales:
        #             cambios_totales.append(tuple([n, m]))
        #             profundidad += 1
        #             if self.validar_solucion(cambios_totales):
        #                 return cambios_totales
        #             else:
        #                 if profundidad == cambios_adicionales:
        #                     cambios_totales.pop()
        #                     profundidad -= 1

        # Método 2
        cambios_posibles = []
        for n in range(len(self.inicio)):
            for m in range(len(self.inicio)):
                cambios_posibles.append(tuple([n, m]))

        while contador < len(cambios_posibles):
            for c in cambios_posibles:
                cambios_totales.append(c)
                profundidad += 1
                if self.validar_solucion(cambios_totales):
                    return cambios_totales
                if profundidad == cambios_adicionales:
                    profundidad -= 1
                    cambios_totales.pop()

        return []  # No se encuentra solución

    def optimizar_solucion(self, cambios: list[tuple[int]]) -> list[tuple[int]]:
        # Del ejemplo entendí que los pares se anulan e impares dejan solo un cambio,
        # pero me quedé con la duda de si esto aplica solo a los cambios separados por un cambio o
        # directamente juntos. Este método contempla que los cambios pueden estar en extremos opuestos de la lista
        # y aún así cancelarse. Si hay algún error, puede deberse a esto.
        cambios_optimizados = copy.deepcopy(cambios)
        for cambio in cambios_optimizados:
            cuenta = cambios_optimizados.count(cambio)
            if cuenta > 1:
                if cuenta//2 == 1:  # El número de este cambio es par
                    # No se deja ninguno en la lista de cambios optimizados
                    for i in range(cuenta):
                        # https://docs.python.org/3/tutorial/datastructures.html
                        cambios_optimizados.remove(cambio)

                elif cuenta//2 == 0:  # El número de este cambio es impar
                    # Se deja el último en la lista de cambios optimizados
                    for i in range(cuenta-1):
                        cambios_optimizados.remove(cambio)

        return cambios_optimizados
