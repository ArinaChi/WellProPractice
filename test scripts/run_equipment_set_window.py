#!/usr/bin/env python3
"""
Тестовый скрипт для запуска окна выбора комплектов оборудования.
Требует настройки .env файла с корректными данными для API.
"""

import sys
import os

# Добавляем корневую папку проекта в путь для импортов
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from PyQt6.QtWidgets import QApplication
from src.config import Config
from src.auth.auth import WellProAuth
from src.ui.equipment_set.equipment_set_window import EquipmentSetWindow

def main():
    app = QApplication(sys.argv)
    
    # Загружаем конфигурацию
    config = Config()
    
    # Выполняем авторизацию
    auth = WellProAuth(config)
    if not auth.login():
        print("Ошибка авторизации!")
        return
    
    # Тестовый ID ствола скважины (нужно заменить на реальный)
    test_wellbore_id = 1
    
    def on_equipment_set_selected(equipment_set_id):
        print(f"Выбран комплект оборудования с ID: {equipment_set_id}")
    
    # Создаем и показываем окно
    window = EquipmentSetWindow(
        api_url=config.api_url,
        jwt_token=auth.token,
        wellbore_id=test_wellbore_id,
        on_equipment_set_selected=on_equipment_set_selected
    )
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main() 