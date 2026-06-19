import socket
import sys
from threading import Thread, Lock
from parametros import HOST, PUERTO_SOCKET, PUERTO_API, TOKEN_AUTENTICACION
from flask import Flask, Response, request, abort, jsonify
from base_de_datos import hashear_password, cargar_usuarios, guardar_usuarios, crear_usuario_nuevo, es_alfanumerico


class Servidor:
    """
    Clase que representa un servidor distribuidor de archivos.
    En cuanto se instancia levanta un socket para escuchar potenciales
    clientes.
    """

    def __init__(self, port_socket: int, port_api: int, host: str) -> None:
        self.host = host
        self.port_socket = port_socket
        self.port_api = port_api
        self.usuarios_conectados = set()
        self.lock_usuarios_conectados = Lock()
        self.lock_usuarios_json = Lock()
        self.clientes = {}
        self.id_clientes = 0
        self.socket_server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        # API Flask
        self.app = Flask(__name__)
        self.app.config["SERVIDOR"] = self
        self._registrar_rutas()

    def _registrar_rutas(self):
        @self.app.route("/auth", methods=["POST"])
        def auth():
            datos = request.get_json()
            username = datos.get("username")
            password = datos.get("password")

            with self.lock_usuarios_json:
                usuarios = cargar_usuarios()

                if username not in usuarios:  # El usuario no existe
                    if not es_alfanumerico(username):  # No es alfanumérico
                        return jsonify({"error": "Nombre de usuario debe ser alfanumérico"}), 400

                    # Crear y guardar nuevo usuario
                    usuarios[username] = crear_usuario_nuevo(password)
                    guardar_usuarios(usuarios)

                    with self.lock_usuarios_conectados:  # agregar a usuarios conectados
                        self.usuarios_conectados.add(username)
                    return jsonify({"mensaje": "Ingreso exitoso", "token": TOKEN_AUTENTICACION}), 200

                # El usuario ya existe
                # Es la clave correcta?
                if usuarios[username]["password"] != hashear_password(password):
                    return jsonify({"error": "Contraseña incorrecta"}), 401

            # Está conectado ya?
            with self.lock_usuarios_conectados:
                if username in self.usuarios_conectados:  # Usuario ya conectado
                    return jsonify({"error": "Otra sesión ya está activa para este usuario"}), 409

            with self.lock_usuarios_conectados:  # agregar a usuarios conectados
                self.usuarios_conectados.add(username)

            return jsonify({"mensaje": "Ingreso exitoso", "token": TOKEN_AUTENTICACION}), 200

    def iniciar_api(self):
        self.app.run(host=self.host, port=self.port_api,
                     debug=False, use_reloader=False)

    def bind_listen(self) -> None:
        """
        Método que conecta el servidor al host y port dado.
        """
        self.socket_server.bind((self.host, self.port_socket))
        self.socket_server.listen()
        print(f"Servidor escuchando en {self.host} : {self.port_socket}")

    def accept_connections_thread(self) -> None:
        """
        Función encargada de aceptar clientes y asignarles un Thread para su atención.
        """
        while True:
            socket_cliente, address = self.socket_server.accept()
            print(f"Nuevo cliente conectado: {socket_cliente} {address}")

            # Creamos nuestro "minion" encargado de escuchar exclusivamente al cliente.
            nuevo_thread = Thread(
                target=self.manejar_cliente, args=(socket_cliente, address))

            # Siempre se recomienda guardar la info del cliente para fácil acceso
            # (administrar clientes, cortar conexiones, etc.)
            self.clientes[self.id_clientes] = nuevo_thread

            self.id_clientes += 1
            nuevo_thread.start()

    def manejar_cliente(self, socket_cliente, address):
        pass


if __name__ == "__main__":
    # Recibimos el puerto y host por consola, pero si no llega damos valores
    # por defecto.
    server = Servidor(PUERTO_SOCKET, PUERTO_API, HOST)
    server.bind_listen()
    thread_api = Thread(target=server.iniciar_api)
    thread_api.start()
    print("Presione Control+C para detener el servidor")
    try:
        server.accept_connections_thread()
    except KeyboardInterrupt:
        print("Cerrando servidor")

    server.socket_server.close()
    exit(1)
