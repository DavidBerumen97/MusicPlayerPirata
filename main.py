from PySide6.QtWidgets import QMainWindow, QFileDialog, QListWidgetItem
from PySide6.QtCore import QThread, Signal, QTimer
from PySide6 import QtWidgets
from ventana_ui import Ui_MainWindow
from pydub import AudioSegment
from pydub.playback import play
from pygame import mixer
import sys,os
#Biblioteca del lado derecho y del lado izquierdo playlist


EXTENSIONES_AUDIO = (".mp3", ".wav", ".ogg", ".m4a", ".flac", ".aac")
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
        self.biblioteca = []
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
        self.subir.clicked.connect(self.subir_en_lista)
        self.bajar.clicked.connect(self.bajar_en_lista)
        self.eliminar.clicked.connect(self.eliminar_cancion)
        self.actionCrear_Playlist.connect
    
    def subir_volumen(self):
        vol = self.horizontalSlider.value()/100
        mixer.music.set_volume(vol)
    
    def reproducir(self, idx: int):
        try:
            mixer.music.load(self.biblioteca[idx])
            mixer.music.play()
        except:
            print(f"Error al cargar")
            return
        
        duracion = len(AudioSegment.from_file(self.biblioteca[idx])) //1000 
        self.tiempo_cancion.setRange(0,duracion)
        self.tiempo_cancion.setValue(0)
        self.offset = 0
        self.actual = idx
        self.pausado = False
        self.listWidget.setCurrentRow(idx)
        
    def estado(self):
        if not self.biblioteca:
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
    
    def subir_en_lista(self):
        fila = self.listWidget.currentRow()
        """Checamos que no sea la primera"""
        if fila <= 0:
            return
        
        if self.actual == fila:
            self.actual = fila - 1
        elif self.actual == fila - 1:
            self.actual = fila
        
        item = self.listWidget.takeItem(fila)
        self.listWidget.insertItem(fila - 1, item)
        self.listWidget.setCurrentRow(fila - 1)
    
    def bajar_en_lista(self):
        fila = self.listWidget.currentRow()
        """Contamos que no se la ultima, porqeu si es la ultima, ya no puede bajar mas"""
        if fila == -1 or fila >= len(self.biblioteca) - 1:
            return
        
        self.biblioteca[fila], self.biblioteca[fila + 1] = self.biblioteca[fila + 1], self.biblioteca[fila]
        
        """Bajamos en la lista"""
        if self.actual == fila:
            self.actual = fila + 1
        elif self.actual == fila + 1:
            self.actual = fila
    
        item = self.listWidget.takeItem(fila)
        self.listWidget.insertItem(fila + 1, item)
        self.listWidget.setCurrentRow(fila + 1)
    
    def eliminar_cancion(self):
        fila = fila = self.listWidget.currentRow()
        if fila == -1:
            return
        
        self.biblioteca.pop(fila)
        self.listWidget.takeItem(fila)

        if len(self.biblioteca)==0:
            mixer.music.stop()
            self.actual-=1
            self.item_actual =-1
            self.pausado = True
            self.tiempo_cancion.setValue(0)
            self.minuto_actual.setText("00:00")
            self.minutos_restantes.setText("00:00")
        
        if fila < self.actual:
            self.actual-=1
        elif fila == self.item_actual:
            mixer.music.stop()
            self.pausado = True
            self.tiempo_cancion.setValue(0)
            self.minuto_actual.setText("00:00")
            self.minutos_restantes.setText("00:00")
            
            self.reproducir(min(fila, len(self.biblioteca)) - 1)
            
        self.item_actual = self.actual     
                
    def siguiente(self):
        if self.biblioteca:
            self.reproducir((self.actual +1)%len(self.biblioteca))
            
    
    def anterior(self):
        if not self.biblioteca:
            return
        if self.actual>0:
            self.reproducir(self.actual -1)
        else:
            self.reproducir(0)
        
    def agregar_a_lista(self,nombre,ruta):
        self.listWidget.addItem(nombre)
        self.biblioteca.append(ruta)
    
    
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
        
        tiempo_actual = self.offset + pos //1000
        tiempo_restante = max(0,self.tiempo_cancion.maximum() - tiempo_actual) 
        minuto = tiempo_actual//60
        segundo = tiempo_actual%60
        minuto_restante = tiempo_restante//60
        segundo_restante = tiempo_restante%60
        valor_actual = f"{minuto:02d}:{segundo:02d}"
        valor_restante = f"{minuto_restante:02d}:{segundo_restante:02d}"
        self.minuto_actual.setText(valor_actual)
        self.minutos_restantes.setText(valor_restante)
        self.tiempo_cancion.setValue(tiempo_actual)
    
    def agregar(self):
        if not hasattr(self,"cola_conversion"):
            self.cola_conversion = []
        if self.hilo and self.hilo.isRunning():
            print("Espera, aún se está convirtiendo la anterior")
            return
        
        carpeta = QFileDialog.getExistingDirectory(
        self, "Selecciona una carpeta de música", "")
        if not carpeta:
            return

        archivos = sorted(os.listdir(carpeta))
        for nombre in archivos:
            ruta = os.path.join(carpeta,nombre)
            if not os.path.isfile(ruta):
                continue
            ext = os.path.splitext(nombre)[1].lower()

            if ext not in EXTENSIONES_AUDIO:
                continue
            
            if ext == ".mp3":
                self.agregar_a_lista(nombre,ruta)
            else:
                self.cola_conversion.append(ruta)
        self._porcesar_conversion_rolas()

    def _porcesar_conversion_rolas(self):
        if not self.cola_conversion:
            return

        
        
        siguiente_ruta = self.cola_conversion.pop(0)
        self.hilo = ConvertirFormatoThread(siguiente_ruta,self)
        self.hilo.listo.connect(self.agregar_a_lista)
        self.hilo.error.connect(print)
        self.hilo.finished.connect(self._porcesar_conversion_rolas)
        self.hilo.start()
        

    
    
if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())