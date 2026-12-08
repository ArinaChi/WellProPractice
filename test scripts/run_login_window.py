import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from PyQt6.QtWidgets import QApplication
from src.config import Config
from src.ui.auth.login_window import LoginWindow

if __name__ == "__main__":
    app = QApplication(sys.argv)
    config = Config()
    window = LoginWindow(config)
    window.show()
    sys.exit(app.exec()) 