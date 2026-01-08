import sys

from PySide6.QtCore import Qt
from PySide6.QtGui import (
    QFont,
    QKeySequence,
    QShortcut,
    QSurfaceFormat,
)
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QLineEdit,
    QFrame,
    QMessageBox,
    QStackedWidget,
    QCheckBox,
)

DEV_PASSWORD = "54321"

# ---------------------------
# Themes (Light + Dark)
# ---------------------------

LIGHT_QSS = """
/* ---- App base ---- */
QWidget {
    background: #EEF2F7;
    color: #0F172A;
    font-family: "Segoe UI";
}
QLabel { background: transparent; }  /* prevents header label "boxes" */

/* ---- Header ---- */
QFrame#HeaderBar {
    background: #0B5ED7;
    border-bottom: 1px solid rgba(0,0,0,0.10);
}
QFrame#HeaderBar QLabel { color: #FFFFFF; }

/* ---- Panels ---- */
QFrame#Panel {
    background: #FFFFFF;
    border: 1px solid #DEE3EA;
    border-radius: 14px;
}

/* ---- Login row ---- */
QFrame#LoginRow {
    background: #F8FAFC;
    border: 1px solid #DEE3EA;
    border-radius: 14px;
}

/* ---- Inputs ---- */
QLineEdit {
    background: #FFFFFF;
    border: 1px solid #CCD5E1;
    border-radius: 12px;
    padding: 10px 12px;
    font-size: 16px;
    color: #0F172A;
}
QLineEdit:focus { border: 1px solid #2563EB; }

/* ---- Primary buttons ---- */
QPushButton#PrimaryButton {
    background: #2563EB;
    color: #FFFFFF;
    border: none;
    border-radius: 12px;
    padding: 10px 16px;
    font-weight: 600;
}
QPushButton#PrimaryButton:hover { background: #1D4ED8; }
QPushButton#PrimaryButton:pressed { background: #1E40AF; }

/* ---- Menu buttons ---- */
QPushButton#MenuButton {
    background: #FFFFFF;
    border: 1px solid #DEE3EA;
    border-radius: 14px;
    padding: 14px 16px;
    text-align: left;
    font-size: 14px;
    font-weight: 600;
    color: #0F172A;
}
QPushButton#MenuButton:hover { background: #F5F7FB; }
QPushButton#MenuButton:pressed { background: #EEF2F7; }

/* ---- Exit button ---- */
QPushButton#ExitButton {
    background: rgba(255,255,255,0.22);
    color: #FFFFFF;
    border: 1px solid rgba(255,255,255,0.35);
    border-radius: 12px;
    padding: 8px 14px;
    font-weight: 600;
}
QPushButton#ExitButton:hover { background: rgba(255,255,255,0.30); }
QPushButton#ExitButton:pressed { background: rgba(255,255,255,0.18); }

/* ---- Message boxes ---- */
QMessageBox { background: #FFFFFF; }
"""

DARK_QSS = """
/* ---- App base ---- */
QWidget {
    background: #0F172A;
    color: #E5E7EB;
    font-family: "Segoe UI";
}
QLabel { background: transparent; }

/* ---- Header ---- */
QFrame#HeaderBar {
    background: #0F172A;
    border-bottom: 1px solid #1F2937;
}
QFrame#HeaderBar QLabel { color: #E5E7EB; }

/* ---- Panels ---- */
QFrame#Panel {
    background: #0F172A;
    border: 1px solid #1F2937;
    border-radius: 14px;
}

/* ---- Login row ---- */
QFrame#LoginRow {
    background: #0B1220;
    border: 1px solid #253042;
    border-radius: 14px;
}

/* ---- Inputs ---- */
QLineEdit {
    background: #0B1220;
    border: 1px solid #253042;
    border-radius: 12px;
    padding: 10px 12px;
    font-size: 16px;
    color: #E5E7EB;
}
QLineEdit:focus { border: 1px solid #3B82F6; }

/* ---- Primary buttons ---- */
QPushButton#PrimaryButton {
    background: #2563EB;
    color: white;
    border: none;
    border-radius: 12px;
    padding: 10px 16px;
    font-weight: 600;
}
QPushButton#PrimaryButton:hover { background: #1D4ED8; }
QPushButton#PrimaryButton:pressed { background: #1E40AF; }

/* ---- Menu buttons ---- */
QPushButton#MenuButton {
    background: #0B1220;
    border: 1px solid #253042;
    border-radius: 14px;
    padding: 14px 16px;
    text-align: left;
    font-size: 14px;
    font-weight: 600;
    color: #E5E7EB;
}
QPushButton#MenuButton:hover { background: #111A2C; }
QPushButton#MenuButton:pressed { background: #0B1220; }

/* ---- Exit button ---- */
QPushButton#ExitButton {
    background: rgba(255,255,255,0.08);
    color: #E5E7EB;
    border: 1px solid rgba(255,255,255,0.18);
    border-radius: 12px;
    padding: 8px 14px;
    font-weight: 600;
}
QPushButton#ExitButton:hover { background: rgba(255,255,255,0.12); }
QPushButton#ExitButton:pressed { background: rgba(255,255,255,0.06); }

/* ---- Message boxes ---- */
QMessageBox { background: #0F172A; }
"""

def apply_theme(app: QApplication, dark: bool) -> None:
    app.setStyleSheet(DARK_QSS if dark else LIGHT_QSS)


# ---------------------------
# UI Widgets
# ---------------------------

class ThemeToggle(QCheckBox):
    """
    Styled as a modern toggle switch.
    Checked = Dark mode ON
    Unchecked = Light mode
    """
    def __init__(self):
        super().__init__()
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFixedSize(62, 30)
        self.setStyleSheet("""
            QCheckBox { spacing: 0px; background: transparent; }
            QCheckBox::indicator {
                width: 62px; height: 30px;
                border-radius: 15px;
                background: rgba(255,255,255,0.14);
                border: 1px solid rgba(255,255,255,0.20);
            }
            QCheckBox::indicator:unchecked {
                background: rgba(255,255,255,0.16);
            }
            QCheckBox::indicator:checked {
                background: rgba(59,130,246,0.45);
                border: 1px solid rgba(59,130,246,0.75);
            }
        """)

    def paintEvent(self, event):
        # Draw the track via QCheckBox, then draw our knob with AA
        super().paintEvent(event)

        from PySide6.QtGui import QPainter, QColor
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing, True)

        knob_d = 24
        y = (self.height() - knob_d) // 2
        x = 4 if not self.isChecked() else (self.width() - knob_d - 4)

        knob = QColor(230, 233, 238) if not self.isChecked() else QColor(210, 218, 230)
        p.setBrush(knob)
        p.setPen(Qt.PenStyle.NoPen)
        p.drawEllipse(x, y, knob_d, knob_d)
        p.end()


class HeaderBar(QFrame):
    def __init__(self, on_exit_clicked=None, on_theme_toggled=None, dark_default=True):
        super().__init__()
        self.setObjectName("HeaderBar")
        self.setFixedHeight(80)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(16, 10, 16, 10)

        left = QVBoxLayout()
        left.setSpacing(2)

        title = QLabel("TCS Computer")
        title.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))

        subtitle = QLabel("Point of Service")
        subtitle.setFont(QFont("Segoe UI", 11))

        left.addWidget(title)
        left.addWidget(subtitle)

        layout.addLayout(left)
        layout.addStretch()

        self.theme_toggle = ThemeToggle()
        self.theme_toggle.setChecked(dark_default)
        if on_theme_toggled:
            self.theme_toggle.toggled.connect(on_theme_toggled)
        layout.addWidget(self.theme_toggle)

        exit_btn = QPushButton("Exit")
        exit_btn.setObjectName("ExitButton")
        exit_btn.setFixedWidth(90)
        if on_exit_clicked:
            exit_btn.clicked.connect(on_exit_clicked)
        layout.addWidget(exit_btn)


class LoginPage(QWidget):
    def __init__(self, on_login_success):
        super().__init__()
        self.on_login_success = on_login_success

        outer = QVBoxLayout(self)
        outer.setContentsMargins(24, 24, 24, 24)

        panel = QFrame()
        panel.setObjectName("Panel")
        outer.addWidget(panel)

        panel_layout = QVBoxLayout(panel)
        panel_layout.setContentsMargins(30, 30, 30, 30)
        panel_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        row = QFrame()
        row.setObjectName("LoginRow")

        row_layout = QHBoxLayout(row)
        row_layout.setContentsMargins(22, 18, 22, 18)
        row_layout.setSpacing(14)

        label = QLabel("Password")
        label.setFont(QFont("Segoe UI", 13, QFont.Weight.DemiBold))

        self.password_input = QLineEdit()
        self.password_input.setFont(QFont("Consolas", 16))
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.setFixedWidth(420)
        self.password_input.setPlaceholderText("Enter password")
        self.password_input.returnPressed.connect(self._attempt_login)

        submit_btn = QPushButton("Submit")
        submit_btn.setObjectName("PrimaryButton")
        submit_btn.setFixedHeight(44)
        submit_btn.setFixedWidth(120)
        submit_btn.clicked.connect(self._attempt_login)

        row_layout.addWidget(label)
        row_layout.addWidget(self.password_input)
        row_layout.addWidget(submit_btn)

        panel_layout.addWidget(row)

    def showEvent(self, event):
        super().showEvent(event)
        self.password_input.setFocus()

    def _attempt_login(self):
        entered = self.password_input.text().strip()
        if entered == DEV_PASSWORD:
            self.password_input.clear()
            self.on_login_success()
            return

        QMessageBox.warning(self, "Login Failed", "Incorrect password.")
        self.password_input.selectAll()
        self.password_input.setFocus()


class MainMenuPage(QWidget):
    def __init__(self):
        super().__init__()

        outer = QVBoxLayout(self)
        outer.setContentsMargins(24, 24, 24, 24)

        panel = QFrame()
        panel.setObjectName("Panel")
        outer.addWidget(panel)

        layout = QVBoxLayout(panel)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(18)

        title = QLabel("Main Menu")
        title.setFont(QFont("Segoe UI", 20, QFont.Weight.Bold))
        layout.addWidget(title)

        for text in ["New Intake", "Find Customer", "Today's Tickets"]:
            btn = QPushButton(text)
            btn.setObjectName("MenuButton")
            btn.setFixedHeight(58)
            layout.addWidget(btn)

        layout.addStretch()


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("TCS POS")
        self.resize(1200, 650)

        self.dark_mode = True  # start dark by default

        root = QWidget()
        root_layout = QVBoxLayout(root)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        self.header = HeaderBar(
            on_exit_clicked=self.close,
            on_theme_toggled=self._on_theme_toggled,
            dark_default=self.dark_mode,
        )
        root_layout.addWidget(self.header)

        self.stack = QStackedWidget()
        root_layout.addWidget(self.stack)

        self.login_page = LoginPage(on_login_success=self._go_main_menu)
        self.main_menu_page = MainMenuPage()

        self.stack.addWidget(self.login_page)
        self.stack.addWidget(self.main_menu_page)
        self.stack.setCurrentWidget(self.login_page)

        self.setCentralWidget(root)

        # F11 toggles fullscreen
        QShortcut(QKeySequence("F11"), self, activated=self.toggle_fullscreen)

    def _on_theme_toggled(self, checked: bool):
        self.dark_mode = checked  # checked True = Dark
        apply_theme(QApplication.instance(), self.dark_mode)

    def _go_main_menu(self):
        self.stack.setCurrentWidget(self.main_menu_page)

    def toggle_fullscreen(self):
        if self.isFullScreen():
            self.showNormal()
        else:
            self.showFullScreen()

    def keyPressEvent(self, event):
        # ESC exits fullscreen
        if event.key() == Qt.Key.Key_Escape and self.isFullScreen():
            self.showNormal()
            return

        # Optional dev convenience: ESC returns to login (when not fullscreen)
        if event.key() == Qt.Key.Key_Escape and not self.isFullScreen():
            if self.stack.currentWidget() is self.main_menu_page:
                self.stack.setCurrentWidget(self.login_page)
                return

        super().keyPressEvent(event)


def main():
    # MSAA for smoother edges (helps with rounded corners / custom painting)
    fmt = QSurfaceFormat()
    fmt.setSamples(4)  # try 4; bump to 8 if you like it and performance is fine
    QSurfaceFormat.setDefaultFormat(fmt)

    # HiDPI pixmaps (crisper rendering on scaled displays)
    QApplication.setAttribute(Qt.ApplicationAttribute.AA_UseHighDpiPixmaps, True)

    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 10))

    # Start in dark mode
    apply_theme(app, dark=True)

    win = MainWindow()
    win.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
