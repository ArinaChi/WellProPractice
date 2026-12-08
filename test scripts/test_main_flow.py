#!/usr/bin/env python3
"""
Тестовый скрипт для проверки основной функциональности приложения
"""
import sys
import os

# Добавляем корневую папку проекта в путь для импорта модулей
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from PyQt6.QtWidgets import QApplication
from src.ui.equipment_set.parameters_selection_window import ParametersSelectionWindow

def test_main_flow():
    """Тестирует основную функциональность"""
    app = QApplication(sys.argv)
    
    # Создаем окно с тестовыми параметрами
    window = ParametersSelectionWindow(
        down_work_default=1500,
        length_limit=2000,
        on_execute=lambda step, start_interval, end_interval: print(f"✅ Выполнить: шаг={step}, начало интервала={start_interval}, конец интервала={end_interval}"),
        on_return_to_start=lambda: print("✅ Кнопка 'Вернуться в начало' работает!")
    )
    
    window.show()
    print("Окно выбора параметров открыто для тестирования")
    print("Проверьте:")
    print("1. Поле 'Длина компоновки' показывает 2000 м")
    print("2. Поле 'Начало интервала спуска' содержит 1500")
    print("3. Поле 'Конец интервала спуска' содержит 2000")
    print("4. Поле 'Шаг спуска' содержит 1")
    print("5. Все поля имеют единицы измерения 'м'")
    print("6. Кнопка 'Вернуться в начало' присутствует внизу окна")
    print("7. При нажатии на кнопку 'Вернуться в начало' в консоли должно появиться сообщение")
    print("8. При нажатии на кнопку 'Выполнить' в консоли должно появиться сообщение с параметрами")
    
    sys.exit(app.exec())

if __name__ == "__main__":
    test_main_flow()
