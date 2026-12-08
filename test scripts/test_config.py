import logging
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.config import Config

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

def test_config():
    try:
        # Создаем экземпляр конфигурации
        config = Config()
        
        # Выводим значения конфигурации
        print("\nПроверка конфигурации:")
        print(f"API URL: {config.api_url}")
        print(f"Username: {config.username}")
        print(f"Password: {config.password}")
        print(f"API Timeout: {config.api_timeout}")
        print(f"API Retry Count: {config.api_retry_count}")
        print(f"API Retry Delay: {config.api_retry_delay}")
        
        print("\nКонфигурация успешно загружена!")
        
    except Exception as e:
        print(f"\nОшибка при загрузке конфигурации: {str(e)}")
        print("\nУбедитесь, что:")
        print("1. Файл .env существует в корневой директории проекта")
        print("2. В файле .env указаны все необходимые переменные:")
        print("   - WELLPRO_API_URL")
        print("   - WELLPRO_USERNAME")
        print("   - WELLPRO_PASSWORD")

if __name__ == "__main__":
    print("DEBUG: os.environ['WELLPRO_USERNAME'] =", os.environ.get('WELLPRO_USERNAME'))
    print("DEBUG: os.environ['WELLPRO_PASSWORD'] =", os.environ.get('WELLPRO_PASSWORD'))
    test_config() 