from PyQt6.QtWidgets import QWidget
from PyQt6.QtCore import Qt, pyqtSignal, QRectF
from PyQt6.QtCore import Qt, pyqtSignal, QRectF
from PyQt6.QtGui import QPainter, QColor
import numpy as np

class WaveformSlider(QWidget):

    posicion_cambiada = pyqtSignal(int)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumHeight(55)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.picos = []       
        self.duracion = 1     
        self.actual = 0       

    def cargar_audio(self, audio_segment, num_barras=120):
        self.duracion = max(1, len(audio_segment) // 1000)
        self.actual = 0

        muestras = np.array(audio_segment.set_channels(1).get_array_of_samples(), dtype=np.float32)
        if len(muestras) == 0:
            self.picos = [0.1] * num_barras
            self.update()
            return
        
        tam_bloque = max(1, len(muestras) // num_barras)
        picos = [
            float(np.max(np.abs(muestras[i : i + tam_bloque])))
            for i in range(0, num_barras * tam_bloque, tam_bloque)
        ]
        max_val = max(picos) or 1.0
        self.picos = [p / max_val for p in picos]
        self.update()

    def set_progreso(self, segundos: int):
        self.actual = max(0, min(segundos, self.duracion))
        self.update()

    def paintEvent(self, event):
        if not self.picos:
            return

        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        w, h = self.width(), self.height()
        n = len(self.picos)
        ancho_paso = w / n
        ancho_barra = max(2, ancho_paso * 0.65)
        progreso_x = (self.actual / self.duracion) * w

        color_activo = QColor("#1DB954")
        color_inactivo = QColor("#4A4A4A")

        for i, pico in enumerate(self.picos):
            x = i * ancho_paso
            alto = max(4, pico * (h - 8))
            y = (h - alto) / 2
            painter.setBrush(color_activo if x <= progreso_x else color_inactivo)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.drawRoundedRect(QRectF(x, y, ancho_barra, alto), 2, 2)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton and self.duracion > 0:
            proporcion = max(0.0, min(1.0, event.position().x() / self.width()))
            nuevo_segundo = int(proporcion * self.duracion)
            self.set_progreso(nuevo_segundo)
            self.posicion_cambiada.emit(nuevo_segundo)