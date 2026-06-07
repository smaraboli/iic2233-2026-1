import sys
from PyQt6.QtCore import pyqtSignal, Qt
from PyQt6.QtWidgets import (
    QWidget, QApplication,
    QLabel,
    QPushButton,
    QLineEdit,
    QHBoxLayout,
    QVBoxLayout,
)

# Me basé en la ayudantía 11 como guía


class VentanaInicio(QWidget):
    senal_verificar = pyqtSignal(str, str)
    senal_abrir_lobby = pyqtSignal()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.init_gui()

    def init_gui(self):
        """
        Este método es para configurar los widgets de la ventana.
        """
        self.setGeometry(100, 100, 300, 400)
        self.setWindowTitle("Ventana de Inicio de sesión")

        # Widgets
        self.label1 = QLabel("DCCuestionados", self)
        self.label1.resize(self.label1.sizeHint())
        self.label1.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label2 = QLabel("El mundo está listo. ¿Lo estás tú?", self)
        self.label2.resize(self.label2.sizeHint())
        self.label2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label3 = QLabel("Antes de comenzar, inicia sesión:", self)
        self.label3.resize(self.label3.sizeHint())

        self.label_usuario = QLabel("Usuario:", self)
        self.label_contrasena = QLabel("Contraseña:", self)
        self.label_advertencia = QLabel("", self)
        self.label_advertencia.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.input_usuario = QLineEdit("", self)
        self.input_contrasena = QLineEdit("", self)

        self.boton_ingresar = QPushButton("Ingresar", self)
        self.boton_ingresar.clicked.connect(self.verificar_contrasena)

        # Layouts
        vbox_usuario = QVBoxLayout()
        vbox_usuario.addWidget(self.label_usuario)
        vbox_usuario.addWidget(self.input_usuario)

        vbox_contrasena = QVBoxLayout()
        vbox_contrasena.addWidget(self.label_contrasena)
        vbox_contrasena.addWidget(self.input_contrasena)

        vbox2 = QVBoxLayout()
        vbox2.addLayout(vbox_usuario)
        vbox2.addLayout(vbox_contrasena)

        vbox = QVBoxLayout()
        vbox.addWidget(self.label1)
        vbox.addWidget(self.label2)
        vbox.addWidget(self.label3)
        vbox.addLayout(vbox2)
        vbox.addWidget(self.boton_ingresar)
        vbox.addWidget(self.label_advertencia)
        self.setLayout(vbox)

    def verificar_contrasena(self):
        self.senal_verificar.emit(
            self.input_usuario.text(), self.input_contrasena.text())

    def mostrar_verificacion(self, aprobado, mensaje):
        self.label_advertencia.setText(mensaje)
        self.label_advertencia.resize(self.label_advertencia.sizeHint())

        if aprobado:
            self.hide()
            self.senal_abrir_lobby.emit()


# Para probar la ventana:
app = QApplication([])
ventana_inicio = VentanaInicio()
# ventana_inicio.senal_indice.connect(ventana_indice.show)
ventana_inicio.show()
sys.exit(app.exec())
