from typing import Self
from tablero import Tablero, Posicion
from copy import deepcopy


class CaminoIterator:
    """
    Clase iterador. Maneja la lógica de moverse por la grilla
    usando __next__ y __iter__. Ignora movimientos inválidos
    e imprime en cada iteración
    """

    def __init__(self, tablero: Tablero, movimientos: list[str]) -> None:
        """
        Guarda el tablero, la lista de movimientos. Agrega todo lo que estimes
        necesario
        """
        self.tablero = tablero
        self.movimientos = movimientos
        # Agrega lo que estimes necesario
        self.vida = 3
        self.posicion_actual = tablero.inicio
        self.contador_movimientos = 0

    def __next__(self) -> Posicion:
        """
        Método que maneja la lógica de iterar. Maneja las
        excepciones y lógica para saltarte movimientos incorrectos
        y contar vidas
        """
        try:
            print(
                f"Intentando movimiento {self.movimientos[self.contador_movimientos]}")
        except IndexError:
            print(
                f"Posición final ({self.posicion_actual.fila}, {self.posicion_actual.columna})")
            raise StopIteration
        try:
            nueva_posicion = self.tablero.mover(
                self.posicion_actual, self.movimientos[self.contador_movimientos])
        except (ValueError, IndexError):
            self.vida -= 1
            self.contador_movimientos += 1
            print(f"Vidas restantes {self.vida}")
            if self.vida == 0:
                print("Has muerto")
                raise StopIteration
            else:
                return self.posicion_actual
        except KeyError:
            self.contador_movimientos += 1
            print(f"Vidas restantes {self.vida}")
            return self.posicion_actual
        else:
            self.posicion_actual = nueva_posicion
            if self.vida < 3:
                self.vida += 1
            self.contador_movimientos += 1
            print(f"Vidas restantes {self.vida}")
            return self.posicion_actual


class CaminoIterable:
    """
    Camino con movimientos para el tablero. Implementa
    __iter__, por lo que se puede iterar.
    """

    def __init__(self, tablero: Tablero, movimientos: list[str]) -> None:
        """
        Guarda el tablero y movimientos
        """
        self.tablero = tablero
        self.movimientos = movimientos

    def __iter__(self) -> CaminoIterator:
        """
        Retorna un iterador de camino
        """
        movimientos = deepcopy(self.movimientos)
        return CaminoIterator(self.tablero, movimientos)
