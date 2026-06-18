import sys
from pathlib import Path
import pyrematch as REmatch


def consulta1(texto_wiki: str) -> list[str]:
    lista = []
    query = REmatch.reql(r"[^=]== !text{[\w ]+} ==[^=]")
    for match in query.finditer(texto_wiki):
        lista.append(
            f"- Título: '{match.group("text")}' - Posición: {match.span("text")}")
    return lista


# with open("wikis/Chile.txt", "r") as archivo:
#     texto = ""
#     for linea in archivo.readlines():
#         texto += linea
#     print(texto)
#     print(consulta1(texto))


def consulta2(texto_wiki: str) -> list[str]:
    lista = []
    query = REmatch.reql(r"[^=]=== !text{[\w ]+} ===[^=]")
    for match in query.finditer(texto_wiki):
        lista.append(
            f"- Subtítulo: '{match.group("text")}' - Posición: {match.span("text")}")
    return lista


def consulta3(texto_wiki: str) -> list[str]:
    lista = []
    query = REmatch.reql(r"==== !text{[^=]+} ====\n!content{[^=]+}\n=")
    for match in query.finditer(texto_wiki):
        lista.append(
            f"- Subsubtítulo: '{match.group("text")}' - Posición: {match.span("content")}")
    return lista


def consulta4(texto_wiki: str) -> list[str]:
    lista = []
    query = REmatch.reql(r"[^=]== !text{[^=]+} ==\n!content{[^=]+}((\n== )|$)")
    for match in query.finditer(texto_wiki):
        lista.append(
            f"- Titulo: '{match.group("text")}' - Posición: {match.span("content")}")
    return lista


def consulta5(texto_wiki: str) -> list[str]:
    lista = []
    query = REmatch.reql(
        r"[^=]=== !text{[^=]+} ===[^=]!content{([^=]|(====))+}\n((== )|(=== ))")
    for match in query.finditer(texto_wiki):
        lista.append(
            f"- Subtítulo: '{match.group("text")}' - Posición: {match.span("content")}")
    return lista


def consulta6(texto_wiki: str) -> list[str]:
    lista = []
    query = REmatch.reql(
        r"[^=]=== !text{[^=]+} ===[^=]!content{[^=]+\n====([^=]|(====))+}\n((== )|(=== ))")
    for match in query.finditer(texto_wiki):
        lista.append(
            f"- Subsubtítulo: '{match.group("text")}' - Posición: {match.span("content")}")
    return lista


if __name__ == "__main__":
    if len(sys.argv) == 1:
        print("Debes pasar un parámetro")
        sys.exit(1)

    nombre_wiki = sys.argv[1]
    archivo = Path("wikis") / f"{nombre_wiki}.txt"

    if not archivo.exists():
        print(f"No existe el archivo '{archivo}'")
        sys.exit(1)

    texto_wiki = archivo.read_text(encoding="utf-8")

    print("# Consulta 1")
    for i in consulta1(texto_wiki):
        print(i)
    print("")
    print("# Consulta 2")
    for i in consulta2(texto_wiki):
        print(i)
    print("")
    print("# Consulta 3")
    for i in consulta3(texto_wiki):
        print(i)
    print("")
    print("# Consulta 4")
    for i in consulta4(texto_wiki):
        print(i)
    print("")
    print("# Consulta 5")
    for i in consulta5(texto_wiki):
        print(i)
    print("")
    print("# Consulta 6")
    for i in consulta6(texto_wiki):
        print(i)
