#!/usr/bin/env python3
"""
Тестовый скрипт для проверки окна выбора параметров
"""
import sys
import os

# Добавляем корневую папку проекта в путь для импорта модулей
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from PyQt6.QtWidgets import QApplication
from src.ui.equipment_set.parameters_selection_window import ParametersSelectionWindow

def test_parameters_window():
    """Тестирует окно выбора параметров"""
    app = QApplication(sys.argv)
    
    # Создаем окно с тестовыми параметрами
    # down_work_default = 1500.5, length_limit = 2000.0
    window = ParametersSelectionWindow(
        down_work_default=1500.5,
        length_limit=2000.0,
        on_execute=lambda step, start_interval, end_interval: print(f"Выполнить: шаг={step}, начало интервала={start_interval}, конец интервала={end_interval}"),
        on_return_to_start=lambda: print("Возврат в начало приложения")
    )
    
    window.show()
    print("Окно выбора параметров открыто для тестирования")
    print("Проверьте:")
    print("1. Поле 'Длина компоновки' показывает 2000.0 м")
    print("2. Поле 'Начало интервала спуска' содержит 1500.5 и его можно редактировать")
    print("3. Поле 'Конец интервала спуска' содержит 2000.0 и его можно редактировать")
    print("4. Поле 'Шаг спуска' содержит 1.0 и его можно редактировать")
    print("5. Все поля принимают дробные значения (например, 1.5, 2.75)")
    print("6. Все поля имеют единицы измерения 'м'")
    print("7. Все поля имеют placeholder текст 'Введите значение'")
    print("8. Кнопка 'Вернуться в начало' присутствует внизу окна")
    print("9. Попробуйте ввести разные значения в поля и нажать 'Выполнить'")
    
    sys.exit(app.exec())

if __name__ == "__main__":
    test_parameters_window()
