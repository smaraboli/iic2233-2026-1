from tablero import Tablero
from visualizador import tablero_a_texto
import os


class DCColores:
    def __init__(self) -> None:
        self.tableros = list()
        # Abrir data aquí
        for nombre in os.listdir("data"):
            ruta = os.path.join("data", nombre)
            self.cargar_tablero(ruta)

        self.tablero_actual = int(-1)
        self.cambios_actuales = []

    # Estoy asumiendo que viene la extensión en el nombre
    def cargar_tablero(self, archivo_tablero: str) -> None:
        # Revisa si el sufijo es .brd
        if archivo_tablero.split(".")[1] == ".brd":
            # Decodificación para brd
            with open(archivo_tablero, "rt", encoding="utf-8") as archivo:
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

                for k in range(N, 2 * N):  # Decodificando meta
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

        # Revisa si el sufijo es .chg
        elif archivo_tablero.split(".")[1] == ".chg":
            # Decodificación para chg
            with open(archivo_tablero, "rt", encoding="utf-8") as archivo:
                lineas = archivo.readlines()  # Lista con cada linea
                N, M, C = lineas.pop(0).strip().split(" ")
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

                for k in range((1 + C) * (N + 1), ((1 + C) * (N + 1)) + N):  # Decodificando meta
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

        self.tableros.append(Tablero(inicio, meta))

    def guardar_cambios(self, nombre_archivo: str) -> None:
        ruta = os.path.join("data", nombre_archivo)
        with open(nombre_archivo, "w", encoding="utf-8") as archivo:
            pass
        pass
