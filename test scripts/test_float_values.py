#!/usr/bin/env python3
"""
Тестовый скрипт для проверки работы с нецелочисленными значениями
"""
import sys
import os

# Добавляем корневую папку проекта в путь для импорта модулей
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

def test_float_values():
    """Тестирует работу с нецелочисленными значениями"""
    
    test_cases = [
        # (start_interval, end_interval, step, expected_iterations, expected_values)
        (1.5, 10.5, 2.5, 4, [1.5, 4.0, 6.5, 9.0]),  # Дробные значения
        (0.5, 5.0, 1.0, 5, [0.5, 1.5, 2.5, 3.5, 4.5]),  # Дробные значения
        (1000.5, 1500.5, 100.0, 6, [1000.5, 1100.5, 1200.5, 1300.5, 1400.5, 1500.5]),  # Большие дробные
        (2.0, 10.0, 3.0, 4, [2.0, 5.0, 8.0, 10.0]),  # Целые значения (как float)
    ]
    
    print("Тестирование работы с нецелочисленными значениями:")
    print("=" * 60)
    
    for start, end, step, expected_iters, expected_values in test_cases:
        print(f"Диапазон {start}-{end} с шагом {step}:")
        
        # Рассчитываем количество итераций: (конец - начало) / шаг, округляем вверх, + 1
        if step > 0:
            diff = end - start
            steps_needed = diff / step
            total_iters = int(steps_needed) + 1
            if steps_needed > int(steps_needed):  # Если есть дробная часть
                total_iters += 1
        else:
            total_iters = 1
        
        print(f"  Ожидаемое количество итераций: {total_iters}")
        
        # Показываем фактические значения
        values = []
        current = start
        while current <= end:
            values.append(current)
            if current + step > end:
                break
            current += step
        
        print(f"  Фактические значения: {values}")
        print(f"  Фактическое количество итераций: {len(values)}")
        
        # Проверяем результаты
        assert len(values) == total_iters, f"Ошибка: ожидалось {total_iters} итераций, получено {len(values)}"
        assert len(values) == expected_iters, f"Ошибка: ожидалось {expected_iters} итераций, получено {len(values)}"
        
        # Проверяем, что последнее значение близко к концу интервала
        if len(values) > 0:
            last_value = values[-1]
            assert abs(last_value - end) < step, f"Ошибка: последнее значение {last_value} слишком далеко от конца {end}"
        
        print(f"  ✅ Тест пройден успешно!")
        print()

if __name__ == "__main__":
    test_float_values()
