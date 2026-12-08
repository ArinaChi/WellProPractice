#!/usr/bin/env python3
"""
Тестовый скрипт для запуска окна выбора стволов скважин.
Требует настройки .env файла с корректными данными для API.
"""

import sys
import os

# Добавляем корневую папку проекта в путь для импортов
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from PyQt6.QtWidgets import QApplication
from src.config import Config
from src.auth.auth import WellProAuth
from src.ui.wellbores.wellbores_window import WellboresWindow

def main():
    app = QApplication(sys.argv)
    
    # Загружаем конфигурацию
    config = Config()
    
    # Выполняем авторизацию
    auth = WellProAuth(config)
    if not auth.login():
        print("Ошибка авторизации!")
        return
    
    # Тестовый ID скважины (нужно заменить на реальный)
    test_well_id = 1
    
    def on_wellbore_selected(wellbore_id):
        print(f"Выбран ствол скважины с ID: {wellbore_id}")
    
    # Создаем и показываем окно
    window = WellboresWindow(
        api_url=config.api_url,
        jwt_token=auth.token,
        well_id=test_well_id,
        on_wellbore_selected=on_wellbore_selected
    )
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main() 