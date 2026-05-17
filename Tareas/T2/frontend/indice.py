from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import (QWidget, QPushButton, QLabel,
                             QHBoxLayout, QVBoxLayout, QGridLayout, QScrollArea)
from PyQt6.QtGui import QPixmap


class VentanaIndice(QWidget):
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
        self.label1 = QLabel('Índice de Juguetes', self)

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

        hbox = QHBoxLayout()
        hbox.addStretch(1)
        hbox.addWidget(self.label1)
        hbox.addStretch(1)

        # Vbox grande

        vbox = QVBoxLayout()
        vbox.addStretch(1)
        vbox.addLayout(hbox)
        vbox.addWidget(self.boton1)
        vbox.addStretch(1)
        vbox.addWidget(self.scroll_area)

        self.setLayout(vbox)
        self.setWindowTitle('Ventana Índice de Juguetes')

    def abrir_ventana_inicio(self):
        self.hide()
        self.senal_inicio.emit()

    def añadir_juguete(self, datos):
        # Creando juguete:
        label_id = QLabel("ID: " + datos[0])
        label_nombre = QLabel("Nombre: " + datos[1])
        label_sprite = QLabel()
        pixmap = QPixmap(datos[2])
        print(datos[2])
        label_sprite.setPixmap(pixmap)

        # Creando vbox:
        vbox_juguete = QVBoxLayout()
        vbox_juguete.addWidget(label_id)
        vbox_juguete.addWidget(label_nombre)
        vbox_juguete.addWidget(label_sprite)

        # Colocando en grid:
        fila = self.indice_actual // self.columnas
        columna = self.indice_actual % self.columnas

        contenedor_juguete = QWidget()
        contenedor_juguete.setLayout(vbox_juguete)

        self.grid.addWidget(contenedor_juguete, fila, columna)
        self.indice_actual += 1
