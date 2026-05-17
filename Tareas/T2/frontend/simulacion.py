from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import (QWidget, QPushButton, QLabel,
                             QHBoxLayout, QVBoxLayout, QGridLayout, QScrollArea)


class VentanaSimulacion(QWidget):
    senal_inicio = pyqtSignal()

    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, *kwargs)
        self.init_gui()
        self.columnas = 3
        self.indice_actual = 0

    def init_gui(self) -> None:
        """
        Este método configura todos los widgets de la ventana.
        """
        self.setGeometry(100, 100, 600, 400)
        self.label1 = QLabel('Simulación del juego', self)

        self.boton1 = QPushButton('Regresar', self)
        self.boton1.resize(self.boton1.sizeHint())
        self.boton1.clicked.connect(self.abrir_ventana_inicio)

        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)

        contenedor = QWidget()
        self.grid = QGridLayout()
        contenedor.setLayout(self.grid)
        self.scroll_area.setWidget(contenedor)

        # Título en un Hbox

        hbox_titulo = QHBoxLayout()
        hbox_titulo.addStretch(1)
        hbox_titulo.addWidget(self.label1)
        hbox_titulo.addStretch(1)

        # Parte izquierda

        vbox2 = QVBoxLayout()
        vbox2.addWidget(self.scroll_area)

        # Parte derecha

        vbox3 = QVBoxLayout()
        self.label_dia = QLabel("Día 1 (22:33) Noche (21:00-23:59)")
        vbox3.addWidget(self.label_dia)

        self.habitats_vacios = QLabel("Hay 3 habitats vacíos")
        vbox3.addWidget(self.habitats_vacios)

        hbox_botones = QHBoxLayout()
        self.step = QPushButton("Step Forward", self)
        self.fast = QPushButton("Fast Forward", self)
        self.flag = QPushButton("Checkered Flag", self)
        hbox_botones.addWidget(self.step)
        hbox_botones.addWidget(self.fast)
        hbox_botones.addWidget(self.flag)
        vbox3.addLayout(hbox_botones)

        hbox_principal = QHBoxLayout()
        hbox_principal.addLayout(vbox2)
        hbox_principal.addLayout(vbox3)

        # Vbox grande

        vbox = QVBoxLayout()
        vbox.addStretch(1)
        vbox.addLayout(hbox_titulo)
        vbox.addWidget(self.boton1)
        vbox.addStretch(1)
        vbox.addLayout(hbox_principal)

        self.setLayout(vbox)
        self.setWindowTitle('Ventana de Simulación')

    def abrir_ventana_inicio(self):
        self.hide()
        self.senal_inicio.emit()
