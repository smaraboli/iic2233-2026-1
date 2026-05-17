from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import (QWidget, QPushButton, QLabel,
                             QHBoxLayout, QVBoxLayout, QFileDialog)

# Basado de un script de los contenidos semana 9


class VentanaInicio(QWidget):
    senal_paths = pyqtSignal(str, str)
    senal_indice = pyqtSignal()
    senal_simulacion = pyqtSignal()

    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, *kwargs)
        self.init_gui()

    def init_gui(self) -> None:
        """
        Este método configura todos los widgets de la ventana.
        """
        self.setGeometry(100, 100, 300, 400)
        self.label1 = QLabel('¡Bienvenido/a al DCCornucopia!', self)

        self.boton1 = QPushButton('Índice de Juguetes', self)
        self.boton1.resize(self.boton1.sizeHint())
        self.boton1.clicked.connect(self.abrir_ventana_indice)

        self.boton2 = QPushButton('Simulación de Juego', self)
        self.boton2.resize(self.boton2.sizeHint())
        self.boton2.clicked.connect(self.abrir_ventana_simulacion)

        self.boton_datos = QPushButton('Elige la carpeta de los datos', self)
        self.boton_datos.clicked.connect(self.carpeta_datos)

        self.boton_sprites = QPushButton(
            'Elige la carpeta de los sprites', self)
        self.boton_sprites.clicked.connect(self.carpeta_sprites)

        # Título en un Hbox

        hbox = QHBoxLayout()
        hbox.addStretch(1)
        hbox.addWidget(self.label1)
        hbox.addStretch(1)

        # Carpetas datos y sprites

        self.datos = 'Ninguna carpeta seleccionada'
        self.sprites = 'Ninguna carpeta seleccionada'

        vbox01 = QVBoxLayout()
        self.label_datos = QLabel(self.datos, self)
        self.label_datos.setWordWrap(True)
        vbox01.addWidget(self.label_datos)
        vbox01.addStretch(1)
        vbox01.addWidget(self.boton_datos)

        vbox02 = QVBoxLayout()
        self.label_sprites = QLabel(self.sprites, self)
        self.label_sprites.setWordWrap(True)
        vbox02.addWidget(self.label_sprites)
        vbox02.addStretch(1)
        vbox02.addWidget(self.boton_sprites)

        hbox2 = QHBoxLayout()
        hbox2.addStretch(1)
        hbox2.addLayout(vbox01)
        hbox2.addLayout(vbox02)
        hbox2.addStretch(1)

        # Vbox grande

        vbox = QVBoxLayout()
        vbox.addStretch(1)
        vbox.addLayout(hbox)
        vbox.addWidget(self.boton1)
        vbox.addLayout(hbox2)
        vbox.addWidget(self.boton2)
        vbox.addStretch(1)
        self.setLayout(vbox)

        self.setWindowTitle('Ventana de Inicio')

    def carpeta_datos(self):
        carpeta = QFileDialog.getExistingDirectory(
            self, "Seleccione carpeta de datos")

        if carpeta:
            self.datos = carpeta
            self.label_datos.setText(carpeta)

    def carpeta_sprites(self):
        carpeta = QFileDialog.getExistingDirectory(
            self, "Seleccione carpeta de datos")

        if carpeta:
            self.sprites = carpeta
            self.label_sprites.setText(carpeta)

    def abrir_ventana_indice(self):
        self.hide()
        self.senal_paths.emit(self.datos, self.sprites)
        self.senal_indice.emit()

    def abrir_ventana_simulacion(self):
        self.hide()
        self.senal_simulacion.emit()


# if __name__ == '__main__':
#     def hook(type, value, traceback) -> None:
#         print(type)
#         print(traceback)
#     sys.__excepthook__ = hook

#     app = QApplication([])
#     ventana_inicio = VentanaInicio()
#     ventana_indice = VentanaIndice()
#     ventana_inicio.senal_indice.connect(ventana_indice.show)
#     ventana_indice.senal_inicio.connect(ventana_inicio.show)
#     ventana_inicio.show()
#     sys.exit(app.exec())
