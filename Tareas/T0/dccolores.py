from tablero import Tablero
from visualizador import tablero_a_texto
import os


class DCColores:
    def __init__(self) -> None:
        self.tableros = list()

        # Abrir data aquí

        for nombre in os.listdir("data"):
            ruta = os.path.join("data", nombre)
            if nombre.split(".")[1] == ".brd":  # Revisa si el sufijo es .brd
                # Decodificación para brd
                with open(ruta, "rt", encoding="utf-8") as archivo:
                    lineas = archivo.readlines()  # Lista con cada linea
                    N, M = lineas.pop(0).strip().split(" ")
                    inicio = []
                    meta = []
                    for i in range(N):  # Decodificando inicio
                        linea_separada = lineas[i].split("")
                        linea_decodificada = []
                        for numero in linea_separada:
                            if numero == "#":
                                linea_decodificada.append(int(1))
                            elif numero == "_":
                                linea_decodificada.append(int(0))
                            elif numero == "0":
                                linea_decodificada.append(int(-1))
                        inicio.append(linea_decodificada[i])

                    for k in range(N, 2*N):  # Decodificando meta
                        linea_separada = lineas[k].split("")
                        linea_decodificada = []
                        for numero in linea_separada:
                            if numero == "#":
                                linea_decodificada.append(int(1))
                            elif numero == "_":
                                linea_decodificada.append(int(0))
                            elif numero == "0":
                                linea_decodificada.append(int(-1))
                        meta.append(linea_decodificada[i])

            elif nombre.split(".")[1] == ".chg":  # Revisa si el sufijo es .chg
                # Decodificación para chg
                pass
            self.tableros.append(Tablero(inicio, meta))

        self.tablero_actual = self.tableros[-1]
        self.cambios_actuales = []

    def cargar_tablero(self, archivo_tablero: str) -> None:
        pass

    def guardar_cambios(self, nombre_archivo: str) -> None:
        pass
