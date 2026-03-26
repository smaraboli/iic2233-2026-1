from bases import Gen, ParDeGenes


class Dominante(Gen):
    """
    Clase que modela el comportamiento de genes dominantes
    """

    def __add__(self, other: Gen) -> ParDeGenes:
        """
        Por completar: Determina el fenotipo y retorna un ParDeGenes
        usando las reglas de dominancia
        """
        return ParDeGenes(gen1=self, gen2=other, fenotipo=str(self.valor))


class Recesivo(Gen):
    """
    Clase que modela el comportamiento de genes recesivos
    """

    def __add__(self, other: Gen) -> ParDeGenes:
        """
        Por completar: Determina el fenotipo y retorna un ParDeGenes
        usando las reglas de dominancia
        """
        return ParDeGenes(gen1=self, gen2=other, fenotipo=other.valor)


class Codominante(Gen):
    """
    Clase que modela el comportamiento de genes codominantes
    """

    def __add__(self, other: Gen) -> ParDeGenes:
        """
        Por completar: Determina el fenotipo y retorna un ParDeGenes
        usando las reglas de dominancia
        """
        if isinstance(other, Codominante):
            if self.valor == other.valor:  # Genes del mismo valor
                return ParDeGenes(gen1=self, gen2=other, fenotipo=self.valor)
            else:  # Genes Codominantes de diferente valor
                return ParDeGenes(gen1=self, gen2=other, fenotipo=f"Mezcla entre {self.valor} y {other.valor}")
        else:  # Gen Dominante y Codominante
            return ParDeGenes(gen1=self, gen2=other, fenotipo=other.valor)
