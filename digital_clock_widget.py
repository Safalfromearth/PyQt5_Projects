import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PyQt5.QtCore import QTimer, QTime, Qt
from PyQt5.QtGui import QFont, QFontDatabase, QPixmap


class DigitalClock(QWidget):
    def __init__(self):
        super().__init__()
        self.time_label = QLabel(self)
        self.bg_label = QLabel(self)
        self.timer = QTimer(self)
        self.old_pos = None

        self.initUI()

    def initUI(self):
        self.setWindowTitle("Digital Clock")
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        self.resize(300, 120)

        # Background setup
        self.bg_label.setGeometry(0, 0, 300, 120)
        self.bg_label.lower()

        # Layout
        vbox = QVBoxLayout()
        vbox.setContentsMargins(0, 0, 0, 0)
        vbox.addWidget(self.time_label)
        self.setLayout(vbox)

        self.time_label.setAlignment(Qt.AlignCenter)
        self.time_label.setMargin(0)

        # Transparent label background
        self.time_label.setStyleSheet("""
            color:cyan;
            background-color: rgba(0, 0, 0, 0);
        """)

        # Font setup
        font_id = QFontDatabase.addApplicationFont("DS-DIGIT.TTF")
        families = QFontDatabase.applicationFontFamilies(font_id)
        if families:
            font_family = families[0]
        else:
            font_family = "Courier"  # fallback font if DS-DIGIT.TTF not found
        my_font = QFont(font_family, 60)
        self.time_label.setFont(my_font)

        # Timer
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)

        self.update_time()
        self.update_background()
        self.center()

    def update_background(self):
        pixmap = QPixmap("background.jpg")
        scaled = pixmap.scaled(
            self.width(),
            self.height(),
            Qt.IgnoreAspectRatio,        # ✅ Stretch to fill exactly — no bars
            Qt.SmoothTransformation
        )
        self.bg_label.setPixmap(scaled)
        self.bg_label.setGeometry(0, 0, self.width(), self.height())  # ✅ Label resizes too

    def resizeEvent(self, event):
        self.update_background()
        super().resizeEvent(event)

    def center(self):
        screen = QApplication.primaryScreen().availableGeometry()
        window = self.frameGeometry()
        window.moveCenter(screen.center())
        self.move(window.topLeft())

    def update_time(self):
        current_time = QTime.currentTime().toString('hh:mm:ss AP')
        self.time_label.setText(current_time)

    def mousePressEvent(self, event):
        self.old_pos = event.globalPos()

    def mouseMoveEvent(self, event):
        if self.old_pos is not None:  # ✅ Safety check added
            delta = event.globalPos() - self.old_pos
            self.move(self.x() + delta.x(), self.y() + delta.y())
            self.old_pos = event.globalPos()

    def mouseReleaseEvent(self, event):
        self.old_pos = None  # ✅ Reset on release to avoid ghost dragging


if __name__ == "__main__":
    app = QApplication(sys.argv)
    clock = DigitalClock()
    clock.show()
    sys.exit(app.exec_())