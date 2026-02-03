from PyQt5.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QMessageBox,
    QFrame,
)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont
from services.api_service import APIService


class LoginDialog(QDialog):
    login_successful = pyqtSignal()

    def __init__(self, api_service: APIService, on_success_callback):
        super().__init__()
        self.api_service = api_service
        self.on_success_callback = on_success_callback
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Chemical Equipment Visualizer - Login")
        self.setFixedSize(400, 300)
        self.setWindowModality(Qt.ApplicationModal)

        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(40, 40, 40, 40)

        title_label = QLabel("Chemical Equipment Visualizer")
        title_label.setFont(QFont("Arial", 16, QFont.Bold))
        title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(title_label)

        subtitle_label = QLabel("Sign in to your account")
        subtitle_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(subtitle_label)

        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setFrameShadow(QFrame.Sunken)
        layout.addWidget(line)

        form_layout = QVBoxLayout()
        form_layout.setSpacing(15)

        username_layout = QVBoxLayout()
        username_label = QLabel("Username:")
        username_layout.addWidget(username_label)
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter username")
        username_layout.addWidget(self.username_input)
        form_layout.addLayout(username_layout)

        password_layout = QVBoxLayout()
        password_label = QLabel("Password:")
        password_layout.addWidget(password_label)
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setPlaceholderText("Enter password")
        password_layout.addWidget(self.password_input)
        form_layout.addLayout(password_layout)

        layout.addLayout(form_layout)

        demo_label = QLabel("Demo credentials: admin / admin123")
        demo_label.setStyleSheet("color: #666; font-size: 12px;")
        demo_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(demo_label)

        self.login_button = QPushButton("Sign In")
        self.login_button.setFixedHeight(40)
        self.login_button.clicked.connect(self.handle_login)
        layout.addWidget(self.login_button)

        self.error_label = QLabel("")
        self.error_label.setStyleSheet("color: red; font-size: 12px;")
        self.error_label.setAlignment(Qt.AlignCenter)
        self.error_label.setWordWrap(True)
        layout.addWidget(self.error_label)

        layout.addStretch()

        self.setLayout(layout)

        self.password_input.returnPressed.connect(self.handle_login)
        self.username_input.setFocus()

    def handle_login(self):
        username = self.username_input.text().strip()
        password = self.password_input.text()

        if not username or not password:
            self.show_error("Please enter both username and password")
            return

        self.login_button.setText("Signing in...")
        self.login_button.setEnabled(False)
        self.error_label.setText("")

        try:
            result = self.api_service.login(username, password)
            self.login_successful.emit()
            self.on_success_callback()
        except Exception as e:
            self.show_error(str(e))
            self.login_button.setText("Sign In")
            self.login_button.setEnabled(True)

    def show_error(self, message):
        self.error_label.setText(message)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Escape:
            self.close()
        else:
            super().keyPressEvent(event)
