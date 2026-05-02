# Frontend/GUI.py
# Billie Dark Fixed GUI (PyQt5)

import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QPushButton,
    QVBoxLayout, QHBoxLayout, QLineEdit, QScrollArea,
    QFrame
)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QColor, QPainter, QRadialGradient, QBrush, QPalette


# --------------------------------------------------
# PATHS
# --------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILES_DIR = os.path.join(BASE_DIR, "Files")
os.makedirs(FILES_DIR, exist_ok=True)


def file_path(name):
    return os.path.join(FILES_DIR, name)


def read_file(name):
    path = file_path(name)
    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8") as f:
            f.write("")
    with open(path, "r", encoding="utf-8") as f:
        return f.read().strip()


def write_file(name, text):
    with open(file_path(name), "w", encoding="utf-8") as f:
        f.write(str(text))


# --------------------------------------------------
# GLOW ORB
# --------------------------------------------------
class Orb(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.radius = 220
        self.direction = 1

        self.timer = QTimer()
        self.timer.timeout.connect(self.animate)
        self.timer.start(35)

        self.setAttribute(Qt.WA_TransparentForMouseEvents)

    def animate(self):
        self.radius += self.direction

        if self.radius > 245:
            self.direction = -1
        if self.radius < 220:
            self.direction = 1

        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        center = self.rect().center()

        gradient = QRadialGradient(center, self.radius + 180)
        gradient.setColorAt(0.0, QColor(255, 0, 255, 220))
        gradient.setColorAt(0.35, QColor(160, 0, 255, 170))
        gradient.setColorAt(0.70, QColor(0, 170, 255, 90))
        gradient.setColorAt(1.0, QColor(0, 0, 0, 0))

        painter.setPen(Qt.NoPen)
        painter.setBrush(QBrush(gradient))
        painter.drawEllipse(center, self.radius, self.radius)

        painter.setBrush(QColor(255, 255, 255, 60))
        painter.drawEllipse(center, 32, 32)


# --------------------------------------------------
# MESSAGE BUBBLE
# --------------------------------------------------
class MessageBubble(QFrame):
    def __init__(self, text, user=False):
        super().__init__()

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        label = QLabel(text)
        label.setWordWrap(True)
        label.setStyleSheet("color:white; font-size:14px;")

        box = QFrame()
        box_layout = QVBoxLayout(box)
        box_layout.setContentsMargins(14, 10, 14, 10)
        box_layout.addWidget(label)

        if user:
            box.setStyleSheet("""
                background:#9333ea;
                border-radius:18px;
            """)
            layout.addStretch()
            layout.addWidget(box)

        else:
            box.setStyleSheet("""
                background:rgba(255,255,255,0.07);
                border:1px solid rgba(255,255,255,0.06);
                border-radius:18px;
            """)
            layout.addWidget(box)
            layout.addStretch()


# --------------------------------------------------
# MAIN SCREEN
# --------------------------------------------------
class MainScreen(QWidget):
    def __init__(self):
        super().__init__()

        self.last_response = ""

        self.setAutoFillBackground(True)
        self.setStyleSheet("""
            QWidget{
                background-color:#05000d;
                color:white;
            }
            QScrollArea{
                background:transparent;
                border:none;
            }
            QScrollBar:vertical{
                width:8px;
                background:transparent;
            }
            QScrollBar::handle:vertical{
                background:#9333ea;
                border-radius:4px;
            }
        """)

        self.orb = Orb(self)
        self.orb.lower()

        main = QVBoxLayout(self)
        main.setContentsMargins(28, 18, 28, 18)
        main.setSpacing(14)

        # ---------------- TOP BAR ----------------
        top = QHBoxLayout()

        title = QLabel("Billie")
        title.setStyleSheet("""
            color:#ff66ff;
            font-size:34px;
            font-weight:bold;
            background:transparent;
        """)

        top.addWidget(title)
        top.addStretch()

        self.min_btn = QPushButton("—")
        self.close_btn = QPushButton("✕")

        for btn in [self.min_btn, self.close_btn]:
            btn.setFixedSize(44, 44)
            btn.setStyleSheet("""
                QPushButton{
                    background:rgba(255,255,255,0.08);
                    border:none;
                    border-radius:22px;
                    color:white;
                    font-size:18px;
                }
                QPushButton:hover{
                    background:#9333ea;
                }
            """)

        self.min_btn.clicked.connect(
            lambda: self.window().showMinimized()
        )
        self.close_btn.clicked.connect(
            lambda: self.window().close()
        )

        top.addWidget(self.min_btn)
        top.addWidget(self.close_btn)

        main.addLayout(top)

        # Greeting
        greet = QLabel("Welcome back, Master.")
        greet.setAlignment(Qt.AlignCenter)
        greet.setStyleSheet("""
            color:#d8b4fe;
            font-size:15px;
            background:transparent;
        """)
        main.addWidget(greet)

        # ---------------- CHAT PANEL ----------------
        panel = QFrame()
        panel.setStyleSheet("""
            background:rgba(255,255,255,0.04);
            border:1px solid rgba(255,255,255,0.07);
            border-radius:24px;
        """)

        panel_layout = QVBoxLayout(panel)
        panel_layout.setContentsMargins(14, 14, 14, 14)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)

        self.feed_widget = QWidget()
        self.feed_widget.setStyleSheet("background:transparent;")

        self.feed = QVBoxLayout(self.feed_widget)
        self.feed.setSpacing(12)
        self.feed.addStretch()

        self.scroll.setWidget(self.feed_widget)
        panel_layout.addWidget(self.scroll)

        main.addWidget(panel, 1)

        # Status
        self.status = QLabel("Ready")
        self.status.setAlignment(Qt.AlignCenter)
        self.status.setStyleSheet("""
            color:#d8b4fe;
            font-size:13px;
            background:transparent;
        """)

        main.addWidget(self.status)

        # ---------------- INPUT ----------------
        bottom = QHBoxLayout()

        self.input_box = QLineEdit()
        self.input_box.setPlaceholderText("Type your message...")
        self.input_box.returnPressed.connect(self.send_message)

        self.input_box.setStyleSheet("""
            QLineEdit{
                background:rgba(255,255,255,0.06);
                border:1px solid rgba(255,255,255,0.06);
                border-radius:22px;
                padding:18px;
                color:white;
                font-size:15px;
            }
        """)

        send = QPushButton("Send")
        send.clicked.connect(self.send_message)

        send.setStyleSheet("""
            QPushButton{
                background:#9333ea;
                border:none;
                border-radius:22px;
                color:white;
                padding:18px 34px;
                font-weight:bold;
            }
            QPushButton:hover{
                background:#c026d3;
            }
        """)

        bottom.addWidget(self.input_box, 1)
        bottom.addWidget(send)

        main.addLayout(bottom)

        # Refresh timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.refresh_ui)
        self.timer.start(500)

    def resizeEvent(self, event):
        super().resizeEvent(event)

        size = min(self.width(), self.height()) + 180

        self.orb.setGeometry(
            (self.width() - size) // 2,
            (self.height() - size) // 2 - 60,
            size,
            size
        )

    def add_message(self, text, user=False):
        self.feed.insertWidget(
            self.feed.count() - 1,
            MessageBubble(text, user)
        )

        QTimer.singleShot(
            100,
            lambda: self.scroll.verticalScrollBar().setValue(
                self.scroll.verticalScrollBar().maximum()
            )
        )

    def send_message(self):
        msg = self.input_box.text().strip()

        if msg:
            self.add_message("You: " + msg, True)
            write_file("Query.data", msg)
            self.input_box.clear()

    def refresh_ui(self):
        self.status.setText(read_file("Status.data"))

        response = read_file("Responses.data")

        if response and response != self.last_response:
            self.last_response = response
            self.add_message("Billie: " + response)


# --------------------------------------------------
# MAIN WINDOW
# --------------------------------------------------
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowFlags(Qt.FramelessWindowHint)
        self.showFullScreen()

        self.setCentralWidget(MainScreen())


# --------------------------------------------------
# START
# --------------------------------------------------
def GraphicalUserInterface():
    app = QApplication(sys.argv)

    app.setStyle("Fusion")

    palette = QPalette()
    palette.setColor(QPalette.Window, QColor(5, 0, 13))
    palette.setColor(QPalette.Base, QColor(5, 0, 13))
    palette.setColor(QPalette.AlternateBase, QColor(5, 0, 13))
    palette.setColor(QPalette.Button, QColor(5, 0, 13))
    palette.setColor(QPalette.Text, QColor(255, 255, 255))
    palette.setColor(QPalette.ButtonText, QColor(255, 255, 255))
    palette.setColor(QPalette.WindowText, QColor(255, 255, 255))

    app.setPalette(palette)

    win = MainWindow()
    win.show()

    sys.exit(app.exec_())