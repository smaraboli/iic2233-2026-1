from backend.nodo_ligado import NodoLigado
from typing import Generator
from utils import (HabitatObjeto, Juguete, JugueteHabitat, JugueteObjeto, JugueteRecurso,
                   ObjetoRecurso, PeriodoDia, RecursoRecurso)

from .carga_archivos import (cargar_juguete, cargar_juguete_habitat,
                             cargar_habitat_objeto, cargar_juguete_objeto,
                             cargar_juguete_recurso, cargar_objeto_recurso,
                             cargar_periodo_dia, cargar_recurso_recurso)

from .consultas_archivos import (int_a_hora, hora_a_int,
                                 ahora_es, recursos_a_partir_de_recurso,
                                 juguetes_producen, juguetes_productivos,
                                 habitats_de_interes, cadena_creacion,
                                 juguetes_a_aparecer, juguetes_autosuficientes,
                                 habitat_eventualmente_creables)

from .consultas_ejecucion import (avanzar_produccion, crear_recursos,
                                  agregar_recursos, por_aparecer,
                                  habitat_creables, manejo_habitat)


def simular(generador_juguete: Generator, generador_juguete_habitat: Generator,
            generador_habitat_objeto: Generator, generador_objeto_recurso: Generator,
            generador_recurso_recurso: Generator, generador_juguete_recurso: Generator,
            generador_juguete_objeto: Generator, generador_periodo_dia: Generator) -> Generator:
    pass
