#!/usr/bin/env python3
"""
Тестовый скрипт для проверки кнопки "Вернуться в начало"
"""
import sys
import os

# Добавляем корневую папку проекта в путь для импорта модулей
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from PyQt6.QtWidgets import QApplication
from src.ui.equipment_set.parameters_selection_window import ParametersSelectionWindow

def test_return_button():
    """Тестирует кнопку 'Вернуться в начало'"""
    app = QApplication(sys.argv)
    
    # Создаем окно с тестовыми параметрами
    window = ParametersSelectionWindow(
        down_work_default=1500,
        length_limit=2000,
        on_execute=lambda step, start_interval, end_interval: print(f"Выполнить: шаг={step}, начало интервала={start_interval}, конец интервала={end_interval}"),
        on_return_to_start=lambda: print("✅ Кнопка 'Вернуться в начало' работает!")
    )
    
    window.show()
    print("Окно выбора параметров открыто для тестирования")
    print("Проверьте:")
    print("1. Кнопка 'Вернуться в начало' присутствует внизу окна")
    print("2. При нажатии на кнопку в консоли должно появиться сообщение")
    print("3. Окно должно закрыться после нажатия")
    
    sys.exit(app.exec())

if __name__ == "__main__":
    test_return_button()
