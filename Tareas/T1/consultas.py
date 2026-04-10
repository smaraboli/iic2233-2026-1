from inicio import limpiar_terminal


def menu_consultas(estado_de_juego):
    limpiar_terminal()
    print(f"""
--------------------------------
           CONSULTA
--------------------------------

Realiza tu consulta a {estado_de_juego.habitacion.personas}
Consulta:
- Sospechoso: {estado_de_juego.sospechoso_a_consultar}
- Arma: {estado_de_juego.arma_a_consultar}

[1] Elegir sospechoso
[2] Elegir arma
[3] Realizar consulta

[4] Volver al menú anterior

Seleccione una accion:
""")
    # print(type(estado_de_juego.habitacion.personas))
    opcion = pedir_opcion_consultas(5)

    if opcion == "1":
        print("Elige un sospechoso por el que preguntar")
        n, opciones2 = mostrar(
            estado_de_juego.listas[2], estado_de_juego, "Personajes")
        opcion2 = pedir_opcion_consultas(n)
        estado_de_juego.sospechoso_a_consultar = opciones2[int(opcion2)-1]
        return "consultas"

    elif opcion == "2":
        print("Elige un arma por la que preguntar")
        n, opciones3 = mostrar(
            estado_de_juego.listas[0], estado_de_juego, "Armas")
        opcion3 = pedir_opcion_consultas(n)
        estado_de_juego.arma_a_consultar = opciones3[int(opcion3)-1]
        return "consultas"

    elif opcion == "3":
        # Encontrar el numero de respuestas a dar
        if estado_de_juego.habitacion.tipo == "oficina":
            n_respuestas = int(
                estado_de_juego.habitacion.personas.respuesta_oficina)
        elif estado_de_juego.habitacion.tipo == "sala de clases":
            n_respuestas = int(
                estado_de_juego.habitacion.personas.respuesta_sala)
        elif estado_de_juego.habitacion.tipo == "patio":
            n_respuestas = int(
                estado_de_juego.habitacion.personas.respuesta_patio)

        print("Como ", estado_de_juego.habitacion.personas, "es",
              estado_de_juego.habitacion.personas.tipo, ", responderá solo",
              n_respuestas, "pregunta(s).")

        # Responder la consulta
        consultas = [estado_de_juego.sospechoso_a_consultar,
                     estado_de_juego.arma_a_consultar,
                     estado_de_juego.habitacion]
        respuestas = responder_consulta(n_respuestas, estado_de_juego.sospechoso_a_consultar,
                                        estado_de_juego.arma_a_consultar, consultas, estado_de_juego)

        # Guardar para el historial:
        estado_de_juego.historial.append(
            Consulta(
                estado_de_juego.habitacion.personas,
                (estado_de_juego.habitacion, respuestas[2]),
                (estado_de_juego.sospechoso_a_consultar, respuestas[0]),
                (estado_de_juego.arma_a_consultar, respuestas[1])
            ))
        # Para la siguiente ronda de consulta
        estado_de_juego.sospechoso_a_consultar = "Seleccione un sospechoso"
        estado_de_juego.arma_a_consultar = "Seleccione un arma"

        # Para dar tiempo de leer antes del siguiente menú
        input("\nAprete cualquier tecla para continuar... ")
        return "dcclue"
    elif opcion == "4":
        return "habitacion"


class Consulta:
    def __init__(self, personaje, habitacion, sospechoso, arma):
        self.personaje = personaje
        self.habitacion = habitacion
        self.sospechoso = sospechoso
        self.arma = arma

    def __str__(self):
        return f"""{self.personaje} en {self.habitacion[0]}:
    Sospechoso: {self.sospechoso[0]}
        Respuesta: {self.sospechoso[1]}
    Arma: {self.arma[0]}
        Respuesta: {self.arma[1]}
    Habitacion: {self.habitacion[0]}
        Respuesta: {self.habitacion[1]}
    """


def pedir_opcion_consultas(n):
    while True:
        opcion = input("> ")
        if opcion in [str(i) for i in range(1, n)]:
            return opcion
        print("Opción inválida, intenta de nuevo.")


def mostrar(lista, estado_de_juego, llave):
    n = 1
    opciones = list()
    for objeto in lista:
        if objeto not in estado_de_juego.personaje_jugador.pistas[llave]:
            if objeto not in estado_de_juego.habitacion.personas.ya_respondido[llave]:
                print(f"[{n}] {objeto}")
                opciones.append(objeto)
        n += 1
    return (n, opciones)


def responder_consulta(n, sospechoso, arma, consultas, estado_de_juego):
    preguntas = list()
    respuestas = list()
    if sospechoso != "Seleccione un sospechoso":
        preguntas.append(["¿El crimen lo hizo", "Personajes", 0])
        respuestas.append("Consulto, pero no le ofrecieron respuesta.")
    else:
        respuestas.append("No se consulto")

    if arma != "Seleccione un arma":
        preguntas.append(["¿El arma asesina es", "Armas", 1])
        respuestas.append("Consulto, pero no le ofrecieron respuesta.")
    else:
        respuestas.append("No se consulto")

    preguntas.append(["¿El crimen se realizó en", "Habitaciones", 2])
    respuestas.append("Consulto, pero no le ofrecieron respuesta.")

    preguntas = preguntas[:n]

    for conector, llave, i in preguntas:
        print(f"\nPregunta: {conector} {consultas[i]}?")

        respuesta = estado_de_juego.habitacion.personas.responder_consulta(
            [i, consultas[i]])
        if respuesta is not None:
            print(f"Respuesta: No. Mira mi pista: {respuesta}")
            estado_de_juego.personaje_jugador.pistas[llave].add(
                respuesta)  # Añade la pista
            for k in range(len(respuestas)):
                if respuestas[k] == "Consulto, pero no le ofrecieron respuesta.":
                    respuestas[k] = "Te mostró su pista."
                    break
        else:
            print("Respuesta: No tengo información al respecto.")
            for k in range(len(respuestas)):
                if respuestas[k] == "Consulto, pero no le ofrecieron respuesta.":
                    respuestas[k] = "Te dijo que no tenía información al respecto."
                    break
    return respuestas
