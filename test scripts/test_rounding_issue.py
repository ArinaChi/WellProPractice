#!/usr/bin/env python3
"""
Тестовый скрипт для демонстрации проблемы с округлением чисел с плавающей точкой
"""
import sys
import os

# Добавляем корневую папку проекта в путь для импорта модулей
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

def test_rounding_issue():
    """Демонстрирует проблему с округлением и её решение"""
    
    print("Демонстрация проблемы с округлением чисел с плавающей точкой:")
    print("=" * 60)
    
    # Пример из вашего случая
    start_interval = 16.3
    step = 1.1
    
    print(f"Начальное значение: {start_interval}")
    print(f"Шаг: {step}")
    print()
    
    # Показываем проблему
    print("ПРОБЛЕМА (без округления):")
    current = start_interval
    for i in range(5):
        print(f"  Итерация {i+1}: {current}")
        current += step
    
    print()
    print("РЕШЕНИЕ (с округлением до 3 знаков):")
    current = start_interval
    for i in range(5):
        rounded_current = round(current, 3)
        print(f"  Итерация {i+1}: {current} → {rounded_current}")
        current += step
    
    print()
    print("Проверка точности:")
    print(f"  16.3 + 1.1 = {16.3 + 1.1}")
    print(f"  round(16.3 + 1.1, 3) = {round(16.3 + 1.1, 3)}")
    print(f"  16.3 + 1.1 == 17.4: {16.3 + 1.1 == 17.4}")
    print(f"  round(16.3 + 1.1, 3) == 17.4: {round(16.3 + 1.1, 3) == 17.4}")
    
    print()
    print("Другие примеры проблем с округлением:")
    problematic_cases = [
        (0.1 + 0.2, "0.1 + 0.2"),
        (0.3 - 0.1, "0.3 - 0.1"),
        (1.1 + 2.2, "1.1 + 2.2"),
        (16.3 + 1.1, "16.3 + 1.1"),
    ]
    
    for result, operation in problematic_cases:
        rounded = round(result, 3)
        print(f"  {operation} = {result}")
        print(f"  round({operation}, 3) = {rounded}")
        print()

if __name__ == "__main__":
    test_rounding_issue()
