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
        if archivo_tablero.endswith(".brd"):
            # Decodificación para brd
            with open(archivo_tablero, "rt", encoding="utf-8") as archivo:
                lineas = archivo.readlines()  # Lista con cada linea
                N, M = lineas.pop(0).strip().split(" ")
                inicio = []
                meta = []
                for i in range(int(N)):  # Decodificando inicio
                    linea_separada = list(lineas[i].strip())
                    linea_decodificada = []
                    for numero in linea_separada:
                        if numero == "#":
                            linea_decodificada.append(int(1))
                        elif numero == "_":
                            linea_decodificada.append(int(0))
                        elif numero == "0":
                            linea_decodificada.append(int(-1))
                    inicio.append(linea_decodificada)

                for k in range(int(N), 2 * int(N)):  # Decodificando meta
                    linea_separada = list(lineas[k].strip())
                    linea_decodificada = []
                    for numero in linea_separada:
                        if numero == "#":
                            linea_decodificada.append(int(1))
                        elif numero == "_":
                            linea_decodificada.append(int(0))
                        elif numero == "0":
                            linea_decodificada.append(int(-1))
                    meta.append(linea_decodificada)

        # Revisa si el sufijo es .chg
        elif archivo_tablero.endswith("chg"):
            # Decodificación para chg
            with open(archivo_tablero, "rt", encoding="utf-8") as archivo:
                lineas = archivo.readlines()  # Lista con cada linea
                N, M, C = lineas.pop(0).strip().split(" ")
                inicio = []
                meta = []
                for i in range(int(N)):  # Decodificando inicio
                    linea_separada = list(lineas[i].strip())
                    linea_decodificada = []
                    for numero in linea_separada:
                        if numero == "#":
                            linea_decodificada.append(int(1))
                        elif numero == "_":
                            linea_decodificada.append(int(0))
                        elif numero == "0":
                            linea_decodificada.append(int(-1))
                    inicio.append(linea_decodificada)

                # Decodificando meta
                for k in range((1 + int(C)) * (int(N) + 1), ((1 + int(C)) * (int(N) + 1)) + int(N)):
                    linea_separada = list(lineas[k].strip())
                    linea_decodificada = []
                    for numero in linea_separada:
                        if numero == "#":
                            linea_decodificada.append(int(1))
                        elif numero == "_":
                            linea_decodificada.append(int(0))
                        elif numero == "0":
                            linea_decodificada.append(int(-1))
                    meta.append(linea_decodificada)

        self.tableros.append(Tablero(inicio, meta))

    def guardar_cambios(self, nombre_archivo: str) -> None:
        ruta = os.path.join("data", nombre_archivo)
        with open(nombre_archivo, "w", encoding="utf-8") as archivo:
            N = len(self.tableros[self.tablero_actual])
            M = len(self.tableros[self.tablero_actual][0])
            C = len(self.cambios_actuales)
            archivo.write(str(N)+" "+str(M)+" "+str(C)+"\n")
            archivo.write(tablero_a_texto(
                self.tableros[self.tablero_actual], modo="texto"))

            for c in range(C):  # Por revisar
                archivo.write(
                    str(self.cambios_actuales[c][0])+" "+str(self.cambios_actuales[c][1])+"\n")
                archivo.write(tablero_a_texto(
                    self.tableros[self.tablero_actual].aplicar_cambios(self.cambios_actuales)))
                archivo.write("\n")
