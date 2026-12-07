# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ventana.ui'
##
## Created by: Qt User Interface Compiler version 6.8.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QLabel, QListWidget, QListWidgetItem,
    QMainWindow, QMenu, QMenuBar, QPushButton,
    QSizePolicy, QSlider, QStatusBar, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.actionAgregar = QAction(MainWindow)
        self.actionAgregar.setObjectName(u"actionAgregar")
        self.actionCrear_Playlist = QAction(MainWindow)
        self.actionCrear_Playlist.setObjectName(u"actionCrear_Playlist")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.play_stop = QPushButton(self.centralwidget)
        self.play_stop.setObjectName(u"play_stop")
        self.play_stop.setGeometry(QRect(320, 400, 88, 34))
        self.next = QPushButton(self.centralwidget)
        self.next.setObjectName(u"next")
        self.next.setGeometry(QRect(510, 400, 88, 34))
        self.pushButton = QPushButton(self.centralwidget)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setGeometry(QRect(140, 400, 88, 34))
        self.horizontalSlider = QSlider(self.centralwidget)
        self.horizontalSlider.setObjectName(u"horizontalSlider")
        self.horizontalSlider.setGeometry(QRect(239, 460, 331, 20))
        self.horizontalSlider.setValue(55)
        self.horizontalSlider.setOrientation(Qt.Orientation.Horizontal)
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(380, 490, 71, 18))
        self.listWidget = QListWidget(self.centralwidget)
        self.listWidget.setObjectName(u"listWidget")
        self.listWidget.setGeometry(QRect(50, 40, 581, 192))
        self.tiempo_cancion = QSlider(self.centralwidget)
        self.tiempo_cancion.setObjectName(u"tiempo_cancion")
        self.tiempo_cancion.setGeometry(QRect(179, 300, 411, 20))
        self.tiempo_cancion.setOrientation(Qt.Orientation.Horizontal)
        self.minuto_actual = QLabel(self.centralwidget)
        self.minuto_actual.setObjectName(u"minuto_actual")
        self.minuto_actual.setGeometry(QRect(140, 330, 58, 18))
        self.minutos_restantes = QLabel(self.centralwidget)
        self.minutos_restantes.setObjectName(u"minutos_restantes")
        self.minutos_restantes.setGeometry(QRect(580, 330, 58, 18))
        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(30, 330, 111, 16))
        self.label_3 = QLabel(self.centralwidget)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(410, 330, 131, 20))
        self.subir = QPushButton(self.centralwidget)
        self.subir.setObjectName(u"subir")
        self.subir.setGeometry(QRect(670, 90, 88, 34))
        self.bajar = QPushButton(self.centralwidget)
        self.bajar.setObjectName(u"bajar")
        self.bajar.setGeometry(QRect(670, 140, 88, 34))
        self.eliminar = QPushButton(self.centralwidget)
        self.eliminar.setObjectName(u"eliminar")
        self.eliminar.setGeometry(QRect(670, 190, 88, 34))
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 30))
        self.menuArchivo = QMenu(self.menubar)
        self.menuArchivo.setObjectName(u"menuArchivo")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuArchivo.menuAction())
        self.menuArchivo.addSeparator()
        self.menuArchivo.addAction(self.actionAgregar)
        self.menuArchivo.addAction(self.actionCrear_Playlist)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.actionAgregar.setText(QCoreApplication.translate("MainWindow", u"Agregar", None))
        self.actionCrear_Playlist.setText(QCoreApplication.translate("MainWindow", u"Crear Playlist", None))
        self.play_stop.setText(QCoreApplication.translate("MainWindow", u"Play/Stop", None))
        self.next.setText(QCoreApplication.translate("MainWindow", u"Next", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"prev", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Volumen", None))
        self.minuto_actual.setText("")
        self.minutos_restantes.setText("")
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Tiempo Actual:", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Timepo Restante:", None))
        self.subir.setText(QCoreApplication.translate("MainWindow", u"Subir", None))
        self.bajar.setText(QCoreApplication.translate("MainWindow", u"Bajar", None))
        self.eliminar.setText(QCoreApplication.translate("MainWindow", u"Eliminar", None))
        self.menuArchivo.setTitle(QCoreApplication.translate("MainWindow", u"Archivo", None))
    # retranslateUi

