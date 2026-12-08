#!/usr/bin/env python3
"""
Тестовый скрипт для проверки конкретного примера: 2-10 с шагом 3
"""
import sys
import os

# Добавляем корневую папку проекта в путь для импорта модулей
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

def test_specific_example():
    """Тестирует конкретный пример: начало=2, конец=10, шаг=3"""
    
    start_interval = 2.0
    end_interval = 10.0
    step = 3.0
    
    print("Тестирование конкретного примера:")
    print(f"Начало интервала: {start_interval}")
    print(f"Конец интервала: {end_interval}")
    print(f"Шаг: {step}")
    print("=" * 50)
    
    # Рассчитываем количество итераций: (конец - начало) / шаг, округляем вверх, + 1
    if step > 0:
        diff = end_interval - start_interval
        steps_needed = diff / step
        total_iters = int(steps_needed) + 1
        if steps_needed > int(steps_needed):  # Если есть дробная часть
            total_iters += 1
    else:
        total_iters = 1
    
    print(f"Ожидаемое количество итераций: {total_iters}")
    
    # Показываем все значения down_work
    values = []
    current = start_interval
    
    while current <= end_interval:
        values.append(current)
        if current + step > end_interval:
            break
        current += step
    
    print(f"Значения down_work: {values}")
    print(f"Фактическое количество итераций: {len(values)}")
    
    # Проверяем, что количество совпадает с ожидаемым
    assert len(values) == total_iters, f"Ошибка: ожидалось {total_iters} итераций, получено {len(values)}"
    
    # Проверяем, что последнее значение равно концу интервала
    assert values[-1] == end_interval, f"Ошибка: последнее значение должно быть {end_interval}, получено {values[-1]}"
    
    print("✅ Тест пройден успешно!")
    print(f"Итерации: {values}")
    print(f"Последний шаг: {values[-1] - values[-2] if len(values) > 1 else 'только одна итерация'}")

if __name__ == "__main__":
    test_specific_example()
