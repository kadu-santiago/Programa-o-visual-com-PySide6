import sys

from qt_core import *
from gui.ui_window import *


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = UI_MainWindow()
        self.ui.setup_ui(self)
        self.ui.left_button_1.clicked.connect(self.toogle_button)
        self.ui.left_button_2.clicked.connect(self.go_to_main)
        self.ui.left_button_3.clicked.connect(self.toogle_button)
        self.ui.left_button_4.clicked.connect(self.toogle_button)
        self.show()
        
    def toogle_button(self):
        start_width=self.ui.left_menu.width()
        if start_width==100:
            end_width=250
        else:
            start_width=250
            end_width=100
        self.animation=QPropertyAnimation(self.ui.left_menu,b"minimumWidth")
        self.animation.setStartValue(start_width)
        self.animation.setEndValue(end_width)
        self.animation.setEasingCurve(QEasingCurve.OutCirc)
        self.animation.setDuration(150)
        self.animation.start()

    def go_to_main(self):
        self.ui.page.setCurrentWidget(self.ui.ui_pages.page_1)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
