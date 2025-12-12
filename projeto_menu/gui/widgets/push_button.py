import os
from qt_core import *

class pyPushButton(QPushButton):
    def __init__(
        self,
        text = "",
        height = 40,
        minimum_width = 50,
        text_padding = 50,
        text_color ="DarkGreen",
        icon_path = "",
        icon_color = "Green",
        btn_color = "lightgreen",
        btn_hover = "paleGreen",
        btn_pressed = "DarkGreen",
        is_active = False
    ):
        super().__init__()

        self.setText(text)
        self.setMaximumHeight(height)
        self.setMinimumHeight(height)
        self.setCursor(Qt.PointingHandCursor)

        self.minimum_width = minimum_width
        self.text_padding = text_padding
        self.text_color = text_color
        self.icon_path = icon_path
        self.icon_color = icon_color
        self.btn_color = btn_color
        self.btn_hover = btn_hover
        self.btn_pressed = btn_pressed
        self.is_active = is_active

        self.setIcon(QIcon(icon_path))
        self.setIconSize(QSize(16, 16))
        self.set_style(
            text_padding=self.text_padding,
            text_color=self.text_color,
            btn_color=self.btn_color,
            btn_hover=self.btn_hover,
            btn_pressed=self.btn_pressed,
            is_active=self.is_active
        )

    def set_style( 
        self,
        text_padding = 50,
        text_color ="DarkGreen",
        btn_color = "lightgreen",
        btn_hover = "paleGreen",
        btn_pressed = "DarkGreen",
        is_active = False
    ):
        style = f"""
            QPushButton{{
                color:{text_color};
                background-color:{btn_color};
                padding-left: {text_padding}px; 
                border-right: 15px solid;
            }}
            QPushButton:hover{{
                color: "pink";
                background-color: {btn_hover};
            }}
            QPushButton:pressed{{
                background-color: {btn_pressed};
            }}
        """
        self.setStyleSheet(style)