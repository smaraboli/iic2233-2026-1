class DCColores:
    def __init__(self) -> None:
        self.tableros = list()
        self.tablero_actual = self.tableros[-1]
        self.cambios_actuales = []

    def cargar_tablero(self, archivo_tablero: str) -> None:
        pass

    def guardar_cambios(self, nombre_archivo: str) -> None:
        pass
