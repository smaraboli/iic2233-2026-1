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
    print(type(estado_de_juego.habitacion.personas))
    opcion = pedir_opcion_consultas(5)
    
    if opcion == "1":
        print("Elige un sospechoso por el que preguntar")
        n, opciones2 = mostrar(estado_de_juego.listas[2], estado_de_juego, "Personajes")
        opcion2 = pedir_opcion_consultas(n)
        estado_de_juego.sospechoso_a_consultar = opciones2[int(opcion2)-1]
        return "consultas"
    
    elif opcion == "2":
        print("Elige un arma por la que preguntar")
        n, opciones3 = mostrar(estado_de_juego.listas[0], estado_de_juego, "Armas")
        opcion3 = pedir_opcion_consultas(n)
        estado_de_juego.arma_a_consultar = opciones3[int(opcion3)-1]
        return "consultas"
    
    elif opcion == "3":
        if estado_de_juego.habitacion.tipo == "oficina":
            n_respuestas = int(estado_de_juego.habitacion.personas.respuesta_oficina)
        elif estado_de_juego.habitacion.tipo == "sala de clases":
            n_respuestas = int(estado_de_juego.habitacion.personas.respuesta_sala)
        elif estado_de_juego.habitacion.tipo == "patio":
            n_respuestas = int(estado_de_juego.habitacion.personas.respuesta_patio)
            
        print("Como ",estado_de_juego.habitacion.personas,"es",
              estado_de_juego.habitacion.personas.tipo, ", responderá solo", 
              n_respuestas, "pregunta(s).")
        consultas = [estado_de_juego.sospechoso_a_consultar, estado_de_juego.arma_a_consultar, estado_de_juego.habitacion]
        i=0
        while i < n_respuestas: 
            no_seleccionado = False # Si no seleccionó una opcion de sospechoso/arma, no responder esa pregunta
            if i == 0: # Personaje
                if estado_de_juego.sospechoso_a_consultar == "Seleccione un sospechoso":
                    i += 1
                conector = "¿El crimen lo hizo"
                llave = "Personajes"
            elif i == 1: # Arma
                if estado_de_juego.arma_a_consultar == "Seleccione un arma":
                    i+=1
                conector = "El arma asesina es"
                llave = "Armas"
            elif i == 2: # Habitacion
                conector = "¿El crimen se realizó en"
                llave = "Habitaciones"
            print(f"Pregunta: {conector} {consultas[i]}?")
            
            respuesta = estado_de_juego.habitacion.personas.responder_consulta([i,consultas[i]])
            if respuesta != None:
                print(f"Respuesta: No. Mira mi pista: {respuesta}")
                estado_de_juego.personaje_jugador.pistas[llave].add(respuesta) # Añade la pista
            else:
                print("No tengo información al respecto.")
            i+=1
            
        input("Aprete cualquier tecla para continuar... ")
        return "dcclue"
    elif opcion == "4":
        return "habitacion"

def pedir_opcion_consultas(n):
    while True:
        opcion = input("> ")
        if opcion in [str(i) for i in range(1,n)]:
            return opcion
        print("Opción inválida, intenta de nuevo.")

def mostrar(lista, estado_de_juego, llave):
    n=1
    opciones = list()
    for objeto in lista:
        if objeto not in estado_de_juego.personaje_jugador.pistas[llave]:
            if objeto not in estado_de_juego.habitacion.personas.ya_respondido[llave]:
                print(f"[{n}] {objeto}")
                opciones.append(objeto)
        n+=1
    return (n, opciones)
    