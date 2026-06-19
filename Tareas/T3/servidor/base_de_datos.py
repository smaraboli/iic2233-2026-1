import os
import json
import hashlib
from parametros import PATH_USUARIOS


def cargar_usuarios():
    if not os.path.exists(PATH_USUARIOS):
        return {}
    with open(PATH_USUARIOS, "r") as f:
        return json.load(f)


def guardar_usuarios(usuarios):
    os.makedirs(os.path.dirname(PATH_USUARIOS), exist_ok=True)
    with open(PATH_USUARIOS, "w") as f:
        json.dump(usuarios, f, indent=4)


def hashear_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def es_alfanumerico(username: str) -> bool:
    return username.isalnum()


def crear_usuario_nuevo(password: str) -> dict:
    return {
        "password": hashear_password(password),
        "puntaje_acumulado_total": 0,
        "victorias": 0,
        "derrotas": 0,
        "partidas_jugadas": 0,
        "puntaje_por_categoria": {},
        "record_por_categoria": {},
    }
