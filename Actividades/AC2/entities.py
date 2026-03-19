from collections import namedtuple
from collections import defaultdict

# Namedtupe que contiene 2 elementos: name (nombre de la persona) y
# award_name (nombre del premio)
Winner = namedtuple('Winner', ('name', 'award_name'))


class AwardStatistics:
    """
    Clase encargada de calcular estadisticas de ganadores de premios (awards)
    """

    def __init__(self):
        """
        Por completar: Inicializa las Estructuras de datos que necesites
        para la clase para poder contestar las consultas eficientemente
        """
        self.oscars = defaultdict(int)
        self.emmys = defaultdict(int)
        self.grammys = defaultdict(int)
        self.tonys = defaultdict(int)
        self.total = defaultdict(int)

    def add_winner(self, name: str, award_name: str) -> None:
        """
        Por completar: Agrega nuevos ganadores de premios
        """
        if award_name == "Oscar":
            self.oscars[str(name)] += 1
        elif award_name == "Emmy":
            self.emmys[str(name)] += 1
        elif award_name == "Grammy":
            self.grammys[str(name)] += 1
        elif award_name == "Tony":
            self.tonys[str(name)] += 1

    def get_top_winner(self) -> tuple[str, int]:
        """
        Por completar: retorna el nombre de la persona con más premios en
        total, y el número de premios.
        En caso de empate retorna cualquiera.
        """
        for ganador in self.oscars.items():
            self.total[ganador[0]] += ganador[1]

        for ganador in self.emmys.items():
            self.total[ganador[0]] += ganador[1]

        for ganador in self.grammys.items():
            self.total[ganador[0]] += ganador[1]

        for ganador in self.tonys.items():
            self.total[ganador[0]] += ganador[1]

        # Ahora self.total debería tener los premios totales
        max = 0
        ganador_maximo = ""
        for n, v in self.total.items():
            if v > max:
                max = v
                ganador_maximo = n

        return (ganador_maximo, max)

    def get_top_winner_in_award(self, award_name: str) -> tuple[str, int]:
        """
        Por completar: retorna el nombre de la persona con más premios
        del premio indicado (award_name) y el número correspondiente.
        En caso de empate retorna cualquiera.
        """
        max = 0
        if award_name == "Oscar":
            for n, v in self.oscars.items():
                if v > max:
                    max = v
                    ganador_maximo = n
            return (ganador_maximo, max)

        elif award_name == "Emmy":
            for n, v in self.emmys.items():
                if v > max:
                    max = v
                    ganador_maximo = n
            return (ganador_maximo, max)

        elif award_name == "Grammy":
            for n, v in self.grammys.items():
                if v > max:
                    max = v
                    ganador_maximo = n
            return (ganador_maximo, max)

        elif award_name == "Tony":
            for n, v in self.tonys.items():
                if v > max:
                    max = v
                    ganador_maximo = n
            return (ganador_maximo, max)

    def get_all_winners_in_award(self, award_name: str) -> set[str]:
        """
        Por completar: retorna un set con todos los ganadores del premio
        indicado (award_name)
        """
        if award_name == "Oscar":
            nombres = set()
            for n in self.oscars.keys():
                nombres.add(n)
            return nombres

        elif award_name == "Emmy":
            nombres = set()
            for n in self.emmys.keys():
                nombres.add(n)
            return nombres

        elif award_name == "Grammy":
            nombres = set()
            for n in self.grammys.keys():
                nombres.add(n)
            return nombres

        elif award_name == "Tony":
            nombres = set()
            for n in self.tonys.keys():
                nombres.add(n)
            return nombres

    def get_egot_winners(self) -> set[str]:
        """
        Por completar: retorna un set con los nombres de las personas
        que han ganado un EGOT (Emmy, Grammy, Oscar, Tony)
        """
        nombres_egot = self.oscars.keys() & self.emmys.keys(
        ) & self.grammys.keys() & self.tonys.keys()
        return nombres_egot
