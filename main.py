from PySide6.QtWidgets import QMainWindow, QFileDialog
from PySide6.QtCore import QThread, Signal
from PySide6 import QtWidgets
from ventana_ui import Ui_MainWindow
from pydub import AudioSegment
from pydub.playback import play
from pygame import mixer
import sys,os




class ConvertirFormatoThread(QThread):
    """Utilizo un hilo para la conversion de los audios, ya que si lo dejamos en el hilo principal
    bloquea la aplicacion hasta que lo convierte"""
    listo = Signal(str, str)
    error = Signal(str)
    
    
    def __init__(self, file, parent = ...):
        super().__init__(parent)
        self.file = file

    
    def run(self):
        nombre = os.path.basename(self.file)
        ruta = os.path.splitext(self.file)[0] +".mp3"
        try:
            AudioSegment.from_file(self.file).export(ruta,format="mp3").close()
            self.listo.emit(nombre,ruta)
        except:
            self.error.emit("No se pudo convertir")
            
    def stop(self):
        self.hilo_corriendo = False
        self.wait()


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, *args, **kwargs):
        QMainWindow.__init__(self, *args, **kwargs)
        self.setupUi(self)
        self.pausado = True
        self.play_list = []
        self.actual = -1
        self.hilo = None
        mixer.init()
        self.subir_volumen()
        self.horizontalSlider.valueChanged.connect(self.subir_volumen)
        self.play_stop.clicked.connect(self.estado)
        self.actionAgregar.triggered.connect(self.agregar)
        self.next.clicked.connect(self.siguiente)
        self.pushButton.clicked.connect(self.anterior)
    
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
    
    def anterior(self):
        if not self.play_list:
            return
        if self.actual>0:
            self.reproducir(self.actual -1)
        else:
            self.reproducir(0)
        
    def agregar_a_lista(self,nombre,ruta):
        self.listWidget.addItem(nombre)
        self.play_list.append(ruta)
    
    def agregar(self):
        if self.hilo and self.hilo.isRunning():
            print("Espera, aún se está convirtiendo la anterior")
            return

        
        archivo = QFileDialog(self)
        
        file, _ = archivo.getOpenFileName(self, "Selecciona una cancion", "","Audio (*.mp3 *.wav *.ogg *.m4a *.flac *.aac)")
        if not file:
            return
        if file.endswith(".mp3"):
            self.agregar_a_lista(os.path.basename(file),file)
        else:
            self.hilo = ConvertirFormatoThread(file,self)
            self.hilo.listo.connect(self.agregar_a_lista)
            self.hilo.error.connect(print)
            self.hilo.start()

    
    
if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())