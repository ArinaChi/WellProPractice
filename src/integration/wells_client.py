import requests
from src.endpoints import WELLS_LIST_ENDPOINT
from src.logging_config import LoggingConfig

class WellsClient:
    def __init__(self, api_url: str, jwt_token: str):
        self.api_url = api_url.rstrip('/')
        self.jwt_token = jwt_token
        self.session = requests.Session()
        self.session.headers.update({
            'Authorization': f'JWT {self.jwt_token}'
        })
        self.logging_config = LoggingConfig()

    def get_wells(self, field_id: int, page=1, page_size=10, name=None):
        """
        Получить список скважин для конкретного месторождения с поддержкой пагинации.
        
        Args:
            field_id (int): ID месторождения
            page (int): номер страницы
            page_size (int): количество элементов на странице
            name (str, optional): фильтр по названию скважины
            
        Returns:
            dict: ответ API с ключами count, next, previous, results
        """
        url = self.api_url + WELLS_LIST_ENDPOINT
        params = {
            'field': field_id,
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
            error_msg = f'Ошибка при получении списка скважин: {str(e)}'
            self.logging_config.log_error(error_msg, e)
            raise 