from PySide6.QtWidgets import QMainWindow, QFileDialog
from PySide6.QtGui import QPixmap, QImage
from PySide6 import QtWidgets
from ventana import Ui_MainWindow
import sys

from pydub import AudioSegment
from pydub.playback import play
from pygame import mixer


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, *args, **kwargs):
        QMainWindow.__init__(self, *args, **kwargs)
        self.setupUi(self)
        self.pausado = True
        self.play_list = []
        self.actual = -1
        mixer.init()
        self.subir_volumen()
        self.horizontalSlider.valueChanged.connect(self.subir_volumen)
        self.play_stop.clicked.connect(self.estado)
        self.actionAgregar.triggered.connect(self.agregar)
        self.next.clicked.connect(self.siguiente)
        
        
    def subir_volumen(self):
        vol = self.horizontalSlider.value()/100
        mixer.music.set_volume(vol)
    
    def reproducir(self, idx: int):
        try:
            mixer.music.load(self.play_list[idx])
            mixer.music.play()
        except:
            print(f"Error al cargar")
            return
        
        self.actual = idx
        self.pausado = False
        self.listWidget.setCurrentRow(idx)
        
    def estado(self):
        if not self.play_list:
            return
        
        if self.actual == -1:
            self.reproducir(0)
        elif self.pausado:
            mixer.music.unpause()
            self.pausado = False
        elif mixer.music.get_busy():
            mixer.music.pause()
            self.pausado = True
        else:
            self.reproducir(self.actual)
    
    def siguiente(self):
        if self.play_list:
            self.reproducir((self.actual +1)%len(self.play_list))
    
    def agregar(self):
        archivo = QFileDialog(self)
        
        file, _ = archivo.getOpenFileName(self, "Selecciona una cacnion", "", ".m4a")
        audio = AudioSegment.from_file(file, format="m4a")
        audio.export(".mp3", format="mp3")
        if file:
            nombre = file.split("/")[-1]
            audio = AudioSegment.from_file(file)
            cancion = audio.export(nombre+".mp3", format="mp3")
            self.listWidget.addItem(nombre)
            self.play_list.append(cancion)
        
    
    
if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())