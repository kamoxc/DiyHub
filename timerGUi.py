

import PyQt5
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QLayout, QGridLayout, QListWidget, QWidget, QVBoxLayout, \
    QHBoxLayout, QBoxLayout

from PyQt5.QtCore import Qt, QTimer

import sys
import time


class primaryBox(QHBoxLayout):

    def __init__(self):
        super().__init__()

        self.label = QLabel()
        self.label.setText("0:0:0")
        self.label.setStyleSheet("""
        
        
        font-size: 130px;
        
        
        
        """)


        self.addWidget(self.label, alignment=Qt.AlignHCenter)







class assWindow(QMainWindow):

    def __init__(self, *args, **kwargs):
        super(assWindow, self).__init__()
        self.setWindowTitle("I'm Gay")

        self.mainBox = primaryBox()

        self.start_time = time.time()
        self.central = QWidget()
        self.central.setLayout(self.mainBox)

        self.setCentralWidget(self.central)
        self.num = 0

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_timer)
        self.timer.start(1000)  # every

    def update_timer(self):
        elapsed = int(time.time() - self.start_time)

        minutes = elapsed // 60
        seconds = elapsed % 60

        self.mainBox.label.setText(f"{minutes}:{seconds:02}")


app = QApplication([])
widow = assWindow()
widow.show()


sys.exit(app.exec_())

