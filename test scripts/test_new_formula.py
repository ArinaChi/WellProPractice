#!/usr/bin/env python3
"""
Тестовый скрипт для проверки новой формулы расчета итераций
"""
import sys
import os
import math

# Добавляем корневую папку проекта в путь для импорта модулей
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

def test_new_formula():
    """Тестирует новую формулу расчета итераций"""
    
    test_cases = [
        # (start_interval, end_interval, step, expected_iterations)
        (2.0, 10.0, 3.0, 4),         # (10-2)/3 = 2.67 → 3+1 = 4
        (1.0, 10.0, 4.0, 4),         # (10-1)/4 = 2.25 → 3+1 = 4
        (1000.0, 1500.0, 100.0, 6),  # (1500-1000)/100 = 5.0 → 5+1 = 6
        (1000.0, 1500.0, 200.0, 4),  # (1500-1000)/200 = 2.5 → 3+1 = 4
        (1.5, 10.5, 2.5, 5),         # (10.5-1.5)/2.5 = 3.6 → 4+1 = 5
    ]
    
    print("Тестирование новой формулы расчета итераций:")
    print("Формула: (конец - начало) / шаг, округляем вверх, + 1")
    print("=" * 60)
    
    for start, end, step, expected in test_cases:
        print(f"Диапазон {start}-{end} с шагом {step}:")
        
        # Применяем новую формулу
        if step > 0:
            diff = end - start
            steps_needed = diff / step
            total_iters = int(steps_needed) + 1
            if steps_needed > int(steps_needed):  # Если есть дробная часть
                total_iters += 1
        else:
            total_iters = 1
        
        print(f"  Разность: {end} - {start} = {diff}")
        print(f"  Шагов нужно: {diff} / {step} = {steps_needed}")
        print(f"  Целая часть: {int(steps_needed)}")
        print(f"  Есть дробная часть: {steps_needed > int(steps_needed)}")
        print(f"  Результат: {total_iters}")
        print(f"  Ожидаемый результат: {expected}")
        
        assert total_iters == expected, f"Ошибка: ожидалось {expected}, получено {total_iters}"
        print(f"  ✅ Тест пройден!")
        print()

if __name__ == "__main__":
    test_new_formula()
