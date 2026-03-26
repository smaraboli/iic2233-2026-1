from bases import Mutable
from dominancia import Dominante, Recesivo, Codominante


class PeloBlanco(Recesivo):
    """
    Es un gen recesivo
    """

    def __init__(self) -> None:
        """
        Llama a super init para llamar a init de la clase padre
        """
        super().__init__(rasgo="pelo", valor="Blanco")


class PeloNegro(Dominante):
    """
    Es un gen dominante
    """

    def __init__(self) -> None:
        """
        Llama a super init para llamar a init de la clase padre
        """
        super().__init__(rasgo="pelo", valor="Negro")


class OjosAzules(Codominante):
    """
    Es un gen codominante
    """

    def __init__(self) -> None:
        """
        Llama a super init para llamar a init de la clase padre
        """
        super().__init__(rasgo="ojos", valor="Azules")


class OjosVerdes(Codominante):
    """
    Es un gen codominante
    """

    def __init__(self) -> None:
        """
        Llama a super init para llamar a init de la clase padre
        """
        super().__init__(rasgo="ojos", valor="Verdes")


class OjosCafes(Dominante, Mutable):
    """
    Es un gen dominante
    """

    def __init__(self) -> None:
        """
        Llama a super init para llamar a init de la clase padre
        """
        super().__init__(rasgo="ojos", valor="Cafes")

    def get_probabilidades_mutar(self):
        return [("Cafes", 0.7), ("Verdes", 0.1), ("Azules", 0.2)]


class OrejasLargas(Codominante):
    """
    Es un gen codominante
    """

    def __init__(self) -> None:
        """
        Llama a super init para llamar a init de la clase padre
        """
        super().__init__(rasgo="orejas", valor="Largas")


class OrejasCortas(Codominante):
    """
    Es un gen codominante
    """

    def __init__(self) -> None:
        """
        Llama a super init para llamar a init de la clase padre
        """
        super().__init__(rasgo="orejas", valor="Cortas")
