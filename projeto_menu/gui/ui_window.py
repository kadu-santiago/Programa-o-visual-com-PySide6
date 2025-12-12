from qt_core import *
from gui.ui_pages import *
from gui.widgets.push_button import *

class UI_MainWindow(object):
    def setup_ui(self, parent):
        parent.setObjectName("MainWindow")
        parent.resize(1200, 720)
        parent.setMinimumSize(960, 540)

        # ===================== CENTRAL FRAME =====================
        self.central_frame = QFrame(parent)
        self.central_frame.setStyleSheet("background-color: #848383;")

        # Layout principal (horizontal)
        self.main_layout = QHBoxLayout(self.central_frame)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

        # ===================== LEFT MENU =====================
        self.left_menu = QFrame()
        self.left_menu.setStyleSheet(
            "background-color: #E8E8E8;"
            "border-left: 4px solid #403E3E;"
            "border-right: 4px solid #403E3E;"
        )
        self.left_menu.setMaximumWidth(100)
        self.left_menu.setMinimumWidth(100)

        self.left_menu_layout = QVBoxLayout(self.left_menu)
        self.left_menu_layout.setContentsMargins(0, 0, 0, 0)
        self.left_menu_layout.setSpacing(0)

        # Top frame (botões)
        self.left_top_frame = QFrame()
        self.left_top_frame.setMinimumHeight(150)
        self.left_top_frame.setStyleSheet("background-color: #3E4A59")
        self.left_top_frame_layout = QVBoxLayout(self.left_top_frame)
        self.left_top_frame_layout.setContentsMargins(5, 5, 5, 5)
        self.left_top_frame_layout.setSpacing(5)

        self.left_button_1 = pyPushButton(text="Tela Cheia", icon_path="icons/full.png", text_padding=5, is_active=True)
        self.left_button_2 = QPushButton
        self.left_button_2.setIcon(QIcon("icons/home.png"))
        self.left_button_2.setIconSize(QSize(16, 16))
        self.left_button_3 = QPushButton
        self.left_button_3.setIcon(QIcon("icons/next.png"))
        self.left_button_3.setIconSize(QSize(16, 16))
        self.left_button_5 = QPushButton
        self.left_button_5.setIcon(QIcon("icons/nextnext.png"))
        self.left_button_5.setIconSize(QSize(16, 16))


        for btn in [self.left_button_1, self.left_button_2, self.left_button_3]:
            btn.setMinimumHeight(30)
            self.left_top_frame_layout.addWidget(btn)

        # Espaçador
        self.left_menu_spacer = QSpacerItem(20, 20, QSizePolicy.Minimum, QSizePolicy.Expanding)

        # Bottom frame (config)
        self.left_bot_frame = QFrame()
        self.left_bot_frame.setMinimumHeight(50)
        self.left_bot_frame.setStyleSheet("background-color: #2F3A48")
        self.left_bot_frame_layout = QVBoxLayout(self.left_bot_frame)
        self.left_bot_frame_layout.setContentsMargins(5, 5, 5, 5)
        self.left_bot_frame_layout.setSpacing(5)

        self.left_button_4 = QPushButton("Config")
        self.left_bot_frame_layout.addWidget(self.left_button_4)

        # Label versão
        self.left_menu_label = QLabel("v1.0")
        self.left_menu_label.setAlignment(Qt.AlignCenter)
        self.left_menu_label.setStyleSheet("color: black; font: 700 10pt 'Segoe UI';")
        self.left_menu_label.setMaximumHeight(50)
        self.left_menu_label.setMinimumHeight(50)

        # Adicionando widgets ao layout da barra lateral
        self.left_menu_layout.addWidget(self.left_top_frame)
        self.left_menu_layout.addItem(self.left_menu_spacer)
        self.left_menu_layout.addWidget(self.left_bot_frame)
        self.left_menu_layout.addWidget(self.left_menu_label)

        # ===================== CONTENT AREA =====================
        self.content = QFrame()
        self.content.setStyleSheet("background-color: #7E7979;")
        self.content_layout = QVBoxLayout(self.content)
        self.content_layout.setContentsMargins(0, 0, 0, 0)
        self.content_layout.setSpacing(0)

        # ===================== TOP BAR =====================
        self.top_bar = QFrame()
        self.top_bar.setMaximumHeight(40)
        self.top_bar.setMinimumHeight(40)
        self.top_bar.setStyleSheet("background-color: #5A5A5A; color: white;")

        self.top_layout = QHBoxLayout(self.top_bar)
        self.top_layout.setContentsMargins(10, 0, 10, 0)
        self.top_layout.setSpacing(10)

        self.top_label = QLabel("Acesse nossa página")
        self.top_label.setStyleSheet("font: 700 12pt 'Segoe UI'; color: white;")
        self.top_layout.addWidget(self.top_label)

        self.top_layout.addItem(QSpacerItem(30, 30, QSizePolicy.Expanding, QSizePolicy.Minimum))

        self.top_label_right = QLabel("| Home")
        self.top_label_right.setStyleSheet("font: 700 12pt 'Segoe UI'; color: white;")
        self.top_layout.addWidget(self.top_label_right)

        self.content_layout.addWidget(self.top_bar)

        # ===================== STACKED PAGES =====================
        self.page = QStackedWidget()
        self.page.setStyleSheet(
            "background-color: #9C9C9C; color: #2C2A2A; font-size: 12pt;"
        )
        self.content_layout.addWidget(self.page)

        # ===================== BOTTOM BAR =====================
        self.bot_bar = QFrame()
        self.bot_bar.setMaximumHeight(25)
        self.bot_bar.setMinimumHeight(25)
        self.bot_bar.setStyleSheet("background-color: #5A5A5A; color: white;")

        self.bot_bar_layout = QHBoxLayout(self.bot_bar)
        self.bot_bar_layout.setContentsMargins(10, 0, 10, 0)
        self.bot_bar_layout.setSpacing(10)

        self.bot_label1 = QLabel("Para mais informações")
        self.bot_label2 = QLabel("By Miyasawa Riquelmy")
        self.bot_label3 = QLabel("@2025")

        for lbl in [self.bot_label1, self.bot_label2, self.bot_label3]:
            lbl.setStyleSheet("font: 700 9pt 'Segoe UI'; color: white;")

        self.bot_bar_layout.addWidget(self.bot_label1)
        self.bot_bar_layout.addStretch()
        self.bot_bar_layout.addWidget(self.bot_label2)
        self.bot_bar_layout.addItem(QSpacerItem(30, 20, QSizePolicy.Expanding, QSizePolicy.Minimum))
        self.bot_bar_layout.addWidget(self.bot_label3)

        self.content_layout.addWidget(self.bot_bar)

        # ===================== UI PAGES =====================
        self.ui_pages = Ui_StackedWidget()
        self.ui_pages.setupUi(self.page)

        self.page.setCurrentWidget(self.ui_pages.page_3)

        # ===================== ADICIONANDO AO LAYOUT PRINCIPAL =====================
        self.main_layout.addWidget(self.left_menu)
        self.main_layout.addWidget(self.content)

        parent.setCentralWidget(self.central_frame)
