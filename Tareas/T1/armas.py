import os


class ObjetoAbstracto:
    def __init__(self, nombre, tipo):
        self.nombre = nombre
        self.tipo = tipo

    def __str__(self):
        return f"{self.nombre}"

    def __repr__(self):
        return f"{self.nombre}"


class Arma(ObjetoAbstracto):
    pass


def abrir_csv(nombre_archivo):
    if os.path.exists("data") and os.path.exists(os.path.join("data", nombre_archivo)):
        path = os.path.join("data", nombre_archivo)
    else:
        print("No existe el directorio /data o el archivo: ", nombre_archivo)
        return None
    with open(path, "r") as archivo:
        lista_archivo = archivo.readlines()
        lista_archivo.pop(0)  # elimina la linea de nombre, tipo,
        return lista_archivo

# path = os.path.join("data","armas.csv")
# armas_archivo = open(path, "r")
# lista_de_armas = armas_archivo.readlines()
# lista_de_armas.pop(0) # elimina la linea nombre, tipo


def abrir_armas():
    lista_de_armas = abrir_csv("armas.csv")
    if lista_de_armas != None:
        n = 0
        for linea in lista_de_armas:
            nombre, tipo = linea.strip().split(",")
            lista_de_armas[n] = Arma(nombre, tipo)
            n += 1
        return lista_de_armas
    else:
        return None
