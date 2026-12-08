from PyQt6.QtWidgets import (
    QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox
)
from PyQt6.QtCore import Qt
from src.config import Config
from src.auth.auth import WellProAuth

class LoginWindow(QWidget):
    def __init__(self, config: Config, on_success=None):
        super().__init__()
        self.config = config
        self.on_success = on_success
        self.setWindowTitle('Авторизация WellPro')
        self.setFixedSize(350, 180)
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout()

        # Логин
        login_label = QLabel('Логин:')
        self.login_input = QLineEdit()
        self.login_input.setText(self.config.username)
        layout.addWidget(login_label)
        layout.addWidget(self.login_input)

        # Пароль
        password_label = QLabel('Пароль:')
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.setText(self.config.password)
        layout.addWidget(password_label)
        layout.addWidget(self.password_input)

        # Кнопка авторизации
        btn_layout = QHBoxLayout()
        self.login_btn = QPushButton('Авторизоваться')
        self.login_btn.clicked.connect(self.try_login)
        btn_layout.addStretch()
        btn_layout.addWidget(self.login_btn)
        layout.addLayout(btn_layout)

        self.setLayout(layout)

    def try_login(self):
        username = self.login_input.text().strip()
        password = self.password_input.text().strip()
        if not username or not password:
            self.show_error('Пожалуйста, введите логин и пароль.')
            return
        auth = WellProAuth(self.config)
        success = auth.login(username=username, password=password)
        if success:
            if self.on_success:
                self.on_success(auth.token)
            self.close()
        else:
            self.show_error('Ошибка авторизации. Проверьте логин и пароль или попробуйте позже.')

    def show_error(self, message):
        msg = QMessageBox(self)
        msg.setIcon(QMessageBox.Icon.Critical)
        msg.setWindowTitle('Ошибка авторизации')
        msg.setText(message)
        msg.setStandardButtons(QMessageBox.StandardButton.Close)
        msg.exec() 