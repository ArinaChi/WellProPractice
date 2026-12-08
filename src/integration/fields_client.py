import requests
from src.endpoints import FIELDS_LIST_ENDPOINT
from src.logging_config import LoggingConfig

class FieldsClient:
    def __init__(self, api_url: str, jwt_token: str):
        self.api_url = api_url.rstrip('/')
        self.jwt_token = jwt_token
        self.session = requests.Session()
        self.session.headers.update({
            'Authorization': f'JWT {self.jwt_token}'
        })
        self.logging_config = LoggingConfig()

    def get_fields(self, page=1, page_size=10, name=None):
        """
        Получить список месторождений с поддержкой пагинации (page, page_size) и фильтрации по name.
        Возвращает dict с ключами: count, next, previous, results
        """
        url = self.api_url + FIELDS_LIST_ENDPOINT
        params = {
            'page': page,
            'page_size': page_size
        }
        if name:
            params['name'] = name
            
        # Логируем запрос
        self.logging_config.log_api_request('GET', url, params=params, headers=self.session.headers)
        
        try:
            response = self.session.get(url, params=params)
            response.raise_for_status()
            response_data = response.json()
            
            # Логируем ответ
            self.logging_config.log_api_response(response.status_code, response_data)
            
            return response_data
        except requests.RequestException as e:
            error_msg = f'Ошибка при получении списка месторождений: {str(e)}'
            self.logging_config.log_error(error_msg, e)
            raise 