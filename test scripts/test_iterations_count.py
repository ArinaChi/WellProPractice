#!/usr/bin/env python3
"""
Тестовый скрипт для проверки правильности расчета количества итераций
"""
import sys
import os

# Добавляем корневую папку проекта в путь для импорта модулей
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

def test_iterations_count():
    """Тестирует правильность расчета количества итераций"""
    
    test_cases = [
        # (start_interval, end_interval, step, expected_iterations)
        (1000.0, 1500.0, 100.0, 6),  # (1500-1000)/100 = 5.0 → 5+1 = 6
        (1000.0, 1500.0, 200.0, 4),  # (1500-1000)/200 = 2.5 → 3+1 = 4
        (1000.0, 1000.0, 100.0, 1),  # (1000-1000)/100 = 0.0 → 0+1 = 1
        (1000.0, 1100.0, 50.0, 3),   # (1100-1000)/50 = 2.0 → 2+1 = 3
        (1000.0, 1200.0, 50.0, 5),   # (1200-1000)/50 = 4.0 → 4+1 = 5
        (2.0, 10.0, 3.0, 4),         # (10-2)/3 = 2.67 → 3+1 = 4
        (1.0, 10.0, 4.0, 4),         # (10-1)/4 = 2.25 → 3+1 = 4
        (0.0, 10.0, 3.0, 4),         # (10-0)/3 = 3.33 → 4+1 = 5
        (1.5, 10.5, 2.5, 4),         # (10.5-1.5)/2.5 = 3.6 → 4+1 = 5
    ]
    
    print("Тестирование расчета количества итераций:")
    print("=" * 50)
    
    for start, end, step, expected in test_cases:
        # Старая формула (неправильная)
        old_formula = (end - start) // step if step > 0 else 1
        
        # Новая формула (правильная): (конец - начало) / шаг, округляем вверх, + 1
        if step > 0:
            diff = end - start
            steps_needed = diff / step
            new_formula = int(steps_needed) + 1
            if steps_needed > int(steps_needed):  # Если есть дробная часть
                new_formula += 1
        else:
            new_formula = 1
        
        # Проверяем, что новая формула дает правильный результат
        assert new_formula == expected, f"Ошибка: {start}-{end} с шагом {step} должно быть {expected} итераций, а не {new_formula}"
        
        print(f"Диапазон {start}-{end} с шагом {step}:")
        print(f"  Старая формула: {old_formula} итераций")
        print(f"  Новая формула:  {new_formula} итераций")
        print(f"  Ожидаемый результат: {expected} итераций")
        
        # Показываем все значения с учетом неполного последнего шага
        values = []
        current = start
        while current <= end:
            values.append(current)
            if current + step > end:
                break
            current += step
        
        print(f"  Фактические значения: {values}")
        print(f"  Количество значений: {len(values)}")
        print()
    
    print("✅ Все тесты пройдены успешно!")
    print("Новая формула корректно рассчитывает количество итераций.")

if __name__ == "__main__":
    test_iterations_count()
