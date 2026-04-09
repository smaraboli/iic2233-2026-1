from collections import namedtuple

Posicion = namedtuple("Posicion", ["fila", "columna"])


class Tablero:
    """
    Maneja la lógica del tablero y movimiento
    """

    def __init__(self, grilla: list[list[str]], inicio: Posicion) -> None:
        """
        Inicializa el tablero dada la grilla y la posicion inicial
        """
        self.grilla = grilla
        self.inicio = inicio

    def mover(self, posicion: Posicion, direccion: str) -> Posicion:
        """
        Recibe una posicion (fila, columna) y una direccion
        "ARRIBA", "ABAJO", "IZQUIERDA" o "DERECHA".
        Retorna la nueva posicion si el movimiento es valido.

        Lanza:
        - KeyError cuando la dirección no existe
        - IndexError si se sale de la grilla
        - ValueError si se intenta pasar por un muro (@)
        """
        if direccion not in ["ARRIBA", "ABAJO", "IZQUIERDA", "DERECHA"]:
            raise KeyError

        fila = int(posicion.fila)
        columna = int(posicion.columna)

        if direccion == "ARRIBA":
            if fila-1 < 0 or fila-1 > len(self.grilla)-1 or fila < 0 or fila > len(self.grilla)-1:
                raise IndexError()
            if self.grilla[fila-1][columna] == "@":
                raise ValueError()
            else:
                return Posicion(fila=fila-1, columna=columna)

        elif direccion == "ABAJO":
            if fila+1 < 0 or fila+1 > len(self.grilla)-1:
                raise IndexError()
            if self.grilla[fila+1][columna] == "@":
                raise ValueError()
            else:
                return Posicion(fila=fila+1, columna=columna)

        elif direccion == "DERECHA":
            if columna+1 < 0 or columna+1 > len(self.grilla[0])-1 or columna < 0 or columna > len(self.grilla[0])-1:
                raise IndexError()
            if self.grilla[fila][columna+1] == "@":
                raise ValueError()
            else:
                return Posicion(fila=fila, columna=columna+1)

        elif direccion == "IZQUIERDA":
            if columna-1 < 0 or columna-1 > len(self.grilla[0])-1:
                raise IndexError()
            if self.grilla[fila-1][columna-1] == "@":
                raise ValueError()
            else:
                return Posicion(fila=fila, columna=columna-1)
