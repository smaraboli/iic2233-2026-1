import sys
import os
from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import (QApplication)
from frontend.inicio import VentanaInicio
from frontend.indice import VentanaIndice
from frontend.simulacion import VentanaSimulacion
from backend.carga_archivos import cargar_juguete


if __name__ == '__main__':
    def hook(type, value, traceback) -> None:
        print(type)
        print(traceback)
    sys.__excepthook__ = hook

    app = QApplication([])
    ventana_inicio = VentanaInicio()
    ventana_indice = VentanaIndice()
    ventana_simulacion = VentanaSimulacion()

    def cargar_archivos(path_datos, path_sprites):
        juguetes = cargar_juguete(os.path.join(path_datos, "juguetes.csv"))

        for juguete in juguetes:
            tupla = (str(juguete.id_juguete), juguete.nombre,
                     os.path.join(path_sprites, juguete.sprite + ".png")
                     )
            ventana_indice.añadir_juguete(tupla)

    ventana_inicio.senal_indice.connect(ventana_indice.show)
    ventana_inicio.senal_paths.connect(cargar_archivos)
    ventana_inicio.senal_simulacion.connect(ventana_simulacion.show)

    ventana_indice.senal_inicio.connect(ventana_inicio.show)

    ventana_simulacion.senal_inicio.connect(ventana_inicio.show)

    ventana_inicio.show()
    sys.exit(app.exec())
