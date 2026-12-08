#!/usr/bin/env python3
"""
Тестовый скрипт для проверки системы логирования
"""
import sys
import os

# Добавляем корневую папку проекта в путь для импорта модулей
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.logging_config import LoggingConfig

def test_logging():
    """Тестирует различные функции логирования"""
    print("Тестирование системы логирования...")
    
    # Инициализируем систему логирования
    logging_config = LoggingConfig("test_minecalc.log")
    
    # Тестируем логирование API запросов
    logging_config.log_api_request(
        method="GET",
        url="https://auth.wellpro.ru/api/v1/fields/",
        params={"page": 1, "page_size": 10},
        headers={"Authorization": "JWT test_token"}
    )
    
    # Тестируем логирование ответов
    logging_config.log_api_response(
        status_code=200,
        response_data={"count": 5, "results": [{"id": 1, "name": "Test Field"}]}
    )
    
    # Тестируем логирование ошибок
    try:
        raise ValueError("Тестовая ошибка")
    except Exception as e:
        logging_config.log_error("Произошла тестовая ошибка", e)
    
    # Тестируем логирование информации
    logging_config.log_info("Тестовое информационное сообщение")
    
    # Тестируем логирование начала расчета
    logging_config.log_calculation_start(
        field_id=1, well_id=2, wellbore_id=3, 
        equipment_set_id=4, step=5, interval=100
    )
    
    # Тестируем логирование итераций
    logging_config.log_iteration(1, 10, 5.0)
    logging_config.log_iteration(2, 10, 10.0)
    
    print("Тестирование завершено. Проверьте файл test_minecalc.log")

if __name__ == "__main__":
    test_logging()
