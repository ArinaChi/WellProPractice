#!/usr/bin/env python3
"""
Тестовый скрипт для проверки редактируемости полей в окне параметров
"""
import sys
import os

# Добавляем корневую папку проекта в путь для импорта модулей
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import QTimer
from src.ui.equipment_set.parameters_selection_window import ParametersSelectionWindow

def test_field_editing():
    """Тестирует редактируемость полей в окне параметров"""
    app = QApplication(sys.argv)
    
    # Создаем окно с тестовыми параметрами
    window = ParametersSelectionWindow(
        down_work_default=1000.0,
        length_limit=2000.0,
        on_execute=lambda step, start_interval, end_interval: print(f"✅ Выполнить: шаг={step}, начало интервала={start_interval}, конец интервала={end_interval}"),
        on_return_to_start=lambda: print("Возврат в начало приложения")
    )
    
    window.show()
    print("Окно выбора параметров открыто для тестирования")
    print("=" * 60)
    print("Проверьте следующие возможности:")
    print()
    print("1. РЕДАКТИРОВАНИЕ ПОЛЕЙ:")
    print("   - Кликните в поле 'Начало интервала спуска' и введите новое значение (например, 500)")
    print("   - Кликните в поле 'Конец интервала спуска' и введите новое значение (например, 1500)")
    print("   - Кликните в поле 'Шаг спуска' и введите новое значение (например, 100)")
    print("   - Убедитесь, что можно выделить и заменить весь текст в полях")
    print()
    print("2. ПОДДЕРЖКА ДРОБНЫХ ЗНАЧЕНИЙ:")
    print("   - Попробуйте ввести: 1.5, 2.75, 1000.5, 0.25")
    print("   - Проверьте, что можно вводить числа с точкой")
    print()
    print("3. ВАЛИДАЦИЯ:")
    print("   - Попробуйте ввести некорректные значения (буквы, символы)")
    print("   - Проверьте, что поля не принимают некорректные значения")
    print()
    print("4. ПЛЕЙСХОЛДЕРЫ:")
    print("   - Очистите поля и проверьте, что появляется текст 'Введите значение'")
    print()
    print("5. КНОПКА 'ВЫПОЛНИТЬ':")
    print("   - Введите корректные значения и нажмите 'Выполнить'")
    print("   - Проверьте, что callback вызывается с правильными значениями")
    print()
    print("6. ПРИМЕРЫ ТЕСТИРОВАНИЯ:")
    print("   - Начало: 500.0, Конец: 1500.0, Шаг: 100.0")
    print("   - Начало: 1.5, Конец: 10.5, Шаг: 2.5")
    print("   - Начало: 0.0, Конец: 5.0, Шаг: 0.5")
    print()
    print("Окно будет открыто 30 секунд для тестирования...")
    
    # Автоматически закрываем окно через 30 секунд
    timer = QTimer()
    timer.timeout.connect(window.close)
    timer.start(30000)  # 30 секунд
    
    sys.exit(app.exec())

if __name__ == "__main__":
    test_field_editing()
