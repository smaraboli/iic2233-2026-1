import os

from sospechosos import Personaje


def guardar(estado_de_juego):
    if estado_de_juego.habitacion == None:
        estado_de_juego.habitacion = "Ningua"

    lista_a_escribir = ["Nombre Usuario: ", estado_de_juego.nombre_usuario, "\n",
                        "Numero de rondas: ", str(
                            estado_de_juego.n_rondas), "\n",
                        "Habitacion actual: ", str(
                            estado_de_juego.habitacion), "\n"
                        ]
    # Personajes NPC
    for personaje in estado_de_juego.personajes_con_pistas:
        nombre = personaje.nombre
        tipo = personaje.tipo
        p1 = personaje.pistas[0]
        p2 = personaje.pistas[1]
        p3 = personaje.pistas[2]
        lista_a_escribir.append(f"{nombre},{tipo},{p1},{p2},{p3}\n")

    # Personajes Jugador
    lista_a_escribir.append("Personaje Jugador: ")
    jugador = estado_de_juego.personaje_jugador
    personajes = jugador.pistas["Personajes"]
    personajes_str = ""
    for p in personajes:
        if not isinstance(p, str):
            personajes_str += f"_{p.nombre}"
        else:
            personajes_str += f"_{p}"
    armas = jugador.pistas["Armas"]
    armas_str = ""
    for a in armas:
        if not isinstance(a, str):
            armas_str += f"_{a.nombre}"
        else:
            armas_str += f"_{a}"
    habitaciones = jugador.pistas["Habitaciones"]
    habitaciones_str = " "
    for h in habitaciones:
        if not isinstance(h, str):
            habitaciones_str += f"_{h.nombre}"
        else:
            habitaciones_str += f"_{h}"
    lista_a_escribir.append(
        f"{jugador.nombre}, {jugador.tipo}, {personajes_str}, {armas_str}, {habitaciones_str}")

    # Triada Culpable
    lista_a_escribir.append("\nTriada Culpable: ")
    v1 = estado_de_juego.verdad["Personaje"]
    v2 = estado_de_juego.verdad["Arma"]
    v3 = estado_de_juego.verdad["Habitacion"]
    lista_a_escribir.append(f"{v1}, {v2}, {v3}")
    with open(os.path.join("data", f"{estado_de_juego.nombre_usuario}.csv"), "w") as archivo:
        archivo.writelines(lista_a_escribir)
    return "dcclue"


def cargar(estado_de_juego, nombre):
    print(os.listdir("data"))
    if os.path.join(f"{nombre}.csv") not in os.listdir("data"):
        print("Ese archivo no se encuentra disponible.")
        return None
    if nombre in ["armas", "habitaciones", "personajes", "pistas"]:
        print("No puedes seleccionar archivos maestros.")
        return None

    with open(os.path.join("data", f"{nombre}.csv"), "r") as archivo:
        lineas = archivo.readlines()

    estado_de_juego.nombre_usuario = lineas[0].strip().split()[2]
    estado_de_juego.n_rondas = int(lineas[1].strip().split()[3])
    estado_de_juego.habitacion = lineas[2].strip().split()[2]

    # Personajes con pistas
    personajes_con_pistas = list()
    for i in range(3, 8):
        personajes_con_pistas.append(
            leer_personaje_con_pista(estado_de_juego.listas, lineas[i]))
    estado_de_juego.personajes_con_pistas = personajes_con_pistas

    # Personaje jugador
    linea_pj = lineas[8].strip().split(",")
    nombre_pj = linea_pj[0].split()[2] + " " + linea_pj[0].split()[3]
    tipo_pj = linea_pj[1]
    p1_pj = set(linea_pj[2].split(","))  # Ojo, son sólo str, no los objetos
    if len(linea_pj) > 3:
        p2_pj = set(linea_pj[3].split(","))
    elif len(linea_pj) > 4:
        p3_pj = set(linea_pj[4].split(","))

    estado_de_juego.personaje_jugador = Personaje(nombre_pj, tipo_pj, 0, 0, 0)
    estado_de_juego.personaje_jugador.pistas["Personajes"] = p1_pj
    if len(linea_pj) > 3:
        estado_de_juego.personaje_jugador.pistas["Armas"] = p2_pj
    elif len(linea_pj) > 4:
        estado_de_juego.personaje_jugador.pistas["Habitaciones"] = p3_pj

    # Verdad
    linea_v = lineas[9].strip().split(",")
    nombre_v = linea_v[0].split()[2] + linea_v[0].split()[3]
    arma_v = linea_v[1]
    habitacion_v = linea_v[2]

    estado_de_juego.verdad = {"Arma": str_por_objeto(estado_de_juego.listas[0], arma_v),
                              "Habitacion": str_por_objeto(estado_de_juego.listas[1], habitacion_v),
                              "Personaje": str_por_objeto(estado_de_juego.listas[2], nombre_v)}

    return "Bien"


def leer_personaje_con_pista(listas, linea):
    linea = linea.strip().split(",")
    nombre = linea[0]
    tipo = linea[1]

    if tipo == "Profesor":
        r_o = 3
        r_s = 2
        r_p = 1

    elif tipo == "Ayudante":
        r_o = 2
        r_s = 3
        r_p = 1

    elif tipo == "Estudiante":
        r_o = 1
        r_s = 2
        r_p = 3

    p1 = str_por_objeto(listas[2], linea[2])  # Personaje
    p2 = str_por_objeto(listas[0], linea[3])  # Arma
    p3 = str_por_objeto(listas[1], linea[4])  # Habitacion

    personaje = Personaje(nombre, tipo, r_o, r_s, r_p)
    personaje.pistas = [p1, p2, p3]

    return personaje


def str_por_objeto(lista, str):
    for objeto in lista:
        if str == objeto.nombre:
            return objeto
