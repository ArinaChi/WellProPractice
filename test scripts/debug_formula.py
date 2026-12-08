#!/usr/bin/env python3
"""
Отладочный скрипт для понимания правильной формулы расчета итераций
"""
import sys
import os

# Добавляем корневую папку проекта в путь для импорта модулей
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

def debug_formula():
    """Отлаживает формулу расчета итераций"""
    
    test_cases = [
        (2, 10, 3),   # должно быть 4 итерации: [2, 5, 8, 10]
        (1, 10, 4),   # должно быть 4 итерации: [1, 5, 9, 10]
        (0, 10, 3),   # должно быть 4 итерации: [0, 3, 6, 9]
        (1000, 1500, 100),  # должно быть 6 итераций: [1000, 1100, 1200, 1300, 1400, 1500]
    ]
    
    print("Отладка формулы расчета итераций:")
    print("=" * 60)
    
    for start, end, step in test_cases:
        print(f"Диапазон {start}-{end} с шагом {step}:")
        
        # Показываем фактические значения
        values = []
        current = start
        while current <= end:
            values.append(current)
            if current + step > end:
                break
            current += step
        
        print(f"  Фактические значения: {values}")
        print(f"  Количество итераций: {len(values)}")
        
        # Тестируем разные формулы
        formula1 = ((end - start) // step) + 1
        formula2 = ((end - start + step - 1) // step)
        formula3 = (end - start) // step + (1 if (end - start) % step != 0 else 0)
        
        print(f"  Формула 1 (конец-начало)/шаг+1: {formula1}")
        print(f"  Формула 2 (конец-начало+шаг-1)/шаг: {formula2}")
        print(f"  Формула 3 с остатком: {formula3}")
        print()

if __name__ == "__main__":
    debug_formula()
