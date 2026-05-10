from __future__ import annotations
from utils import NodoLigadoAbstracto


class NodoLigado(NodoLigadoAbstracto):
    def insertar(self, other: NodoLigado) -> NodoLigado:
        if other.id < self.id:  # Antes que actual
            other.siguiente = self
            return other

        if self.siguiente is None:  # Condición de término
            self.siguiente = other
            return self

        self.siguiente = self.siguiente.insertar(
            other)  # Delega al siguiente nodo
        return self  # Cabeza (o cabeza actual)

    def remover(self, id: int) -> NodoLigado | None:
        if self.id == id:  # Nodo a remover
            return self.siguiente  # Se remueve

        if self.siguiente is not None:  # Si no es el último
            self.siguiente = self.siguiente.remover(
                id)  # Se actualiza el siguiente

        return self  # Se retorna la cabeza / no se remueve de la lista

    def buscar(self, id: int) -> NodoLigado | None:
        if self.id == id:
            return self

        if self.siguiente is None:
            return None

        return self.siguiente.buscar(id)
