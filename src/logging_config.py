import logging
import os
from datetime import datetime

class LoggingConfig:
    """Конфигурация системы логирования для приложения MineCalc"""

    cutLenght = 200
    
    def __init__(self, log_file_path: str = "minecalc.log"):
        self.log_file_path = log_file_path
        self._setup_logging()
    
    def _setup_logging(self):
        """Настраивает систему логирования"""
        # Очищаем файл при запуске приложения
        if os.path.exists(self.log_file_path):
            try:
                # Пробуем очистить файл, а не удалять его
                with open(self.log_file_path, 'w', encoding='utf-8') as f:
                    f.write('')
                print(f"Файл логов {self.log_file_path} очищен")
            except Exception as e:
                print(f"Не удалось очистить файл логов: {e}")
                # Если не удалось очистить, продолжаем работу
        
        # Настраиваем корневой логгер
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(self.log_file_path, encoding='utf-8'),
                logging.StreamHandler()  # Также выводим в консоль
            ]
        )
        
        # Создаем логгер для API запросов
        self.api_logger = logging.getLogger('api')
        self.api_logger.setLevel(logging.INFO)
        
        # Создаем логгер для ошибок
        self.error_logger = logging.getLogger('errors')
        self.error_logger.setLevel(logging.ERROR)
        
        # Записываем информацию о запуске приложения
        self.api_logger.info("=" * 80)
        self.api_logger.info("=" * 80)
    
    def log_api_request(self, method: str, url: str, params: dict = None, headers: dict = None, data: dict = None):
        """Логирует API запрос"""
        self.api_logger.info(f"API ЗАПРОС:")
        self.api_logger.info(f"  Метод: {method}")
        self.api_logger.info(f"  URL: {url}")
        if params:
            self.api_logger.info(f"  Параметры: {params}")
        if headers:
            # Скрываем токен в логах
            safe_headers = headers.copy()
            if 'Authorization' in safe_headers:
                safe_headers['Authorization'] = 'JWT ***HIDDEN***'
            self.api_logger.info(f"  Заголовки: {safe_headers}")
        if data:
            self.api_logger.info(f"  Данные: {data}")
    
    def log_api_response(self, status_code: int, response_data: dict = None, response_text: str = None):
        """Логирует ответ API"""
        self.api_logger.info(f"API ОТВЕТ:")
        self.api_logger.info(f"  Статус: {status_code}")
        if response_data:
            self.api_logger.info(f"  Данные: {response_data}")
        if response_text:
            self.api_logger.info(f"  Текст: {response_text}")
        self.api_logger.info("=" * self.cutLenght)
    
    def log_error(self, error_message: str, exception: Exception = None):
        """Логирует ошибки"""
        self.error_logger.error(f"ОШИБКА: {error_message}")
        if exception:
            self.error_logger.error(f"Исключение: {str(exception)}")
            self.error_logger.error(f"Тип исключения: {type(exception).__name__}")
        self.error_logger.error("=" * self.cutLenght)
    
    def log_info(self, message: str):
        """Логирует информационные сообщения"""
        self.api_logger.info(f"ИНФО: {message}")
    
    def log_calculation_start(self, field_id: int, well_id: int, wellbore_id: int, equipment_set_id: int, step: int, interval: int):
        """Логирует начало расчета"""
        self.api_logger.info(f"НАЧАЛО РАСЧЕТА:")
        self.api_logger.info(f"  Field ID: {field_id}")
        self.api_logger.info(f"  Well ID: {well_id}")
        self.api_logger.info(f"  Wellbore ID: {wellbore_id}")
        self.api_logger.info(f"  Equipment Set ID: {equipment_set_id}")
        self.api_logger.info(f"  Шаг: {step}")
        self.api_logger.info(f"  Интервал: {interval}")
        self.api_logger.info("=" * self.cutLenght)
    
    def log_iteration(self, iteration_num: int, total_iterations: int, down_work: float):
        """Логирует итерацию расчета"""
        self.api_logger.info(f"ИТЕРАЦИЯ {iteration_num}/{total_iterations} (down_work={down_work})")
