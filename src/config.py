import os
import logging
from typing import Optional
from dotenv import load_dotenv

class Config:
    """Класс для работы с конфигурацией приложения"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._load_env()
        
    def _load_env(self) -> None:
        """Загружает переменные окружения из .env файла"""
        try:
            load_dotenv()
            self._validate_config()
        except Exception as e:
            self.logger.error(f"Ошибка при загрузке конфигурации: {str(e)}")
            raise

    def _validate_config(self) -> None:
        """Проверяет наличие всех необходимых переменных окружения"""
        required_vars = [
            'WELLPRO_API_URL',
            'WELLPRO_USERNAME',
            'WELLPRO_PASSWORD'
        ]
        
        missing_vars = [var for var in required_vars if not os.getenv(var)]
        if missing_vars:
            raise ValueError(f"Отсутствуют обязательные переменные окружения: {', '.join(missing_vars)}")

    @property
    def api_url(self) -> str:
        """Возвращает базовый URL API"""
        return os.getenv('WELLPRO_API_URL', '')

    @property
    def username(self) -> str:
        """Возвращает имя пользователя"""
        return os.getenv('WELLPRO_USERNAME', '')

    @property
    def password(self) -> str:
        """Возвращает пароль"""
        return os.getenv('WELLPRO_PASSWORD', '')

    @property
    def api_timeout(self) -> int:
        """Возвращает таймаут для API запросов в секундах"""
        return int(os.getenv('API_TIMEOUT', '30'))

    @property
    def api_retry_count(self) -> int:
        """Возвращает количество попыток повторного подключения"""
        return int(os.getenv('API_RETRY_COUNT', '3'))

    @property
    def api_retry_delay(self) -> int:
        """Возвращает задержку между попытками подключения в секундах"""
        return int(os.getenv('API_RETRY_DELAY', '5')) 