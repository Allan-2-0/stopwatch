import sys
import time
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QHBoxLayout
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QFont, QPalette, QColor

class Stopwatch(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("PyQt5 Stopwatch")
        self.setFixedSize(350, 200)

        palette = QPalette()
        palette.setColor(QPalette.Window, QColor("#1e1f29"))
        self.setPalette(palette)

        self.running = False
        self.start_time = 0
        self.elapsed_time = 0

        self.label = QLabel("00:00:00")
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setFont(QFont("Arial", 36, QFont.Bold))
        self.label
        self.start_btn = QPushButton("Start")
        self.stop_btn = QPushButton("Stop")
        self.reset_btn = QPushButton("Reset")

        btn_style = """
            QPushButton {
                font-size: 14px;
                font-weight: bold;
                padding: 8px;
                border-radius: 8px;
                color: white;
            }
        """

        self.start_btn.setStyleSheet(btn_style + "background-color: #00c853;")
        self.stop_btn.setStyleSheet(btn_style + "background-color: #d50000;")
        self.reset_btn.setStyleSheet(btn_style + "background-color: #2962ff;")

        self.start_btn.clicked.connect(self.start)
        self.stop_btn.clicked.connect(self.stop)
        self.reset_btn.clicked.connect(self.reset)

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_time)

        h_layout = QHBoxLayout()
        h_layout.addWidget(self.start_btn)
        h_layout.addWidget(self.stop_btn)
        h_layout.addWidget(self.reset_btn)

        v_layout = QVBoxLayout()
        v_layout.addWidget(self.label)
        v_layout.addLayout(h_layout)

        self.setLayout(v_layout)

    def start(self):
        if not self.running:
            self.start_time = time.time() - self.elapsed_time
            self.running = True
            self.timer.start(100)

    def stop(self):
        self.running = False
        self.timer.stop()

    def reset(self):
        self.running = False
        self.timer.stop()
        self.elapsed_time = 0
        self.label.setText("00:00:00")

    def update_time(self):
        if self.running:
            self.elapsed_time = time.time() - self.start_time
            t = time.strftime("%H:%M:%S", time.gmtime(self.elapsed_time))
            self.label.setText(t)


app = QApplication(sys.argv)
window = Stopwatch()
window.show()
sys.exit(app.exec_())
