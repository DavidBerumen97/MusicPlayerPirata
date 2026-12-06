from PySide6.QtWidgets import QMainWindow, QFileDialog
from PySide6.QtCore import QThread, Signal, QTimer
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
        self.offset = 0          # segundo desde el que empezó la reproducción actual
        self.timer = QTimer(self)
        self.timer.setInterval(500)
        self.timer.timeout.connect(self.actualizar_slider)
        self.timer.start()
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
        self.tiempo_cancion.sliderReleased.connect(self.seleccionar_minuto)
    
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
        
        duracion = len(AudioSegment.from_file(self.play_list[idx])) //1000 
        self.tiempo_cancion.setRange(0,duracion)
        self.tiempo_cancion.setValue(0)
        self.offset = 0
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
    
    
    def seleccionar_minuto(self):
        momento = self.tiempo_cancion.value()
        mixer.music.play(start=momento)
        self.offset = momento
        self.minuto_actual.setNum(momento)
        if self.pausado:
            mixer.music.pause()
    
    def actualizar_slider(self):
        if self.actual == -1 or self.tiempo_cancion.isSliderDown():
            return
        
        if self.pausado:
            return
        
        pos = mixer.music.get_pos()
        if not mixer.music.get_busy():
            self.siguiente()
            return
        
        self.minuto_actual.setNum(self.offset + pos //1000)
        self.minutos_restantes.setNum(self.tiempo_cancion.maximum()-self.offset + pos //1000)
        self.tiempo_cancion.setValue(self.offset + pos //1000)
    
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