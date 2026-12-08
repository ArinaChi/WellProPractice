import requests
import logging
from src.config import Config
from src.endpoints import JWT_AUTH_ENDPOINT
from src.logging_config import LoggingConfig

class WellProAuth:
    def __init__(self, config: Config):
        self.config = config
        self.logger = logging.getLogger(__name__)
        self.logging_config = LoggingConfig()
        self.session = requests.Session()
        self.token = None

    def login(self, username=None, password=None) -> bool:
        """
        Выполняет авторизацию по логину и паролю через WellPro API (JWT).
        """
        url = self.config.api_url.rstrip('/') + JWT_AUTH_ENDPOINT
        data = {
            'username': username if username is not None else self.config.username,
            'password': password if password is not None else self.config.password
        }
        
        # Логируем запрос
        self.logging_config.log_api_request('POST', url, data=data)
        
        try:
            response = self.session.post(url, json=data, timeout=self.config.api_timeout)
            response.raise_for_status()
            resp_json = response.json()
            
            # Логируем ответ
            self.logging_config.log_api_response(response.status_code, resp_json)
            
            if 'access' in resp_json:
                self.token = resp_json['access']
                self.logger.info('Авторизация прошла успешно!')
                self.logging_config.log_info('Авторизация прошла успешно!')
                print('Авторизация прошла успешно!')
                # print(f'JWT токен: {self.token}')
                return True
            else:
                error_msg = f'Ошибка авторизации: {resp_json}'
                self.logger.error(error_msg)
                self.logging_config.log_error(error_msg)
                print(f'Ошибка авторизации: {resp_json}')
                return False
        except requests.RequestException as e:
            error_msg = f'Ошибка соединения с API: {str(e)}'
            self.logger.error(error_msg)
            self.logging_config.log_error(error_msg, e)
            print(f'Ошибка соединения с API: {str(e)}')
            return False 