import requests
from src.endpoints import CALCULATIONS_LIST_ENDPOINT, CALCULATION_DETAIL_ENDPOINT
from src.logging_config import LoggingConfig

class CalculationsClient:
    def __init__(self, api_url: str, jwt_token: str):
        self.api_url = api_url.rstrip('/')
        self.jwt_token = jwt_token
        self.session = requests.Session()
        self.session.headers.update({
            'Authorization': f'JWT {self.jwt_token}'
        })
        self.logging_config = LoggingConfig()

    def get_calculations(self, field_id: int, well_id: int, wellbore_id: int, equipment_set_id: int, 
                        page=1, page_size=10):
        """
        Получить список расчетов с заданными параметрами.
        
        Args:
            field_id: ID выбранного месторождения
            well_id: ID выбранной скважины
            wellbore_id: ID выбранного ствола скважины
            equipment_set_id: ID выбранного комплекта оборудования
            page: Номер страницы (начиная с 1)
            page_size: Размер страницы
            
        Returns:
            dict с ключами: count, next, previous, results
        """
        url = self.api_url + CALCULATIONS_LIST_ENDPOINT
        params = {
            'field': field_id,
            'well': well_id,
            'wellbore': wellbore_id,
            'equip': equipment_set_id,
            'last_date': 'true',  # Захардкоженный параметр
            'code': '2',          # Захардкоженный параметр
            'page': page,
            'page_size': page_size
        }
            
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
            error_msg = f'Ошибка при получении списка расчетов: {str(e)}'
            self.logging_config.log_error(error_msg, e)
            raise 

    def get_calculation_by_id(self, calculation_id: int):
        """
        Получить расчёт по его ID (GET /api/v1/calculations/{id}/)
        Args:
            calculation_id: ID расчёта
        Returns:
            dict: информация о расчёте
        """
        url = self.api_url + CALCULATION_DETAIL_ENDPOINT.format(id=calculation_id)
        
        # Логируем запрос
        self.logging_config.log_api_request('GET', url, headers=self.session.headers)
        
        try:
            response = self.session.get(url)
            response.raise_for_status()
            response_data = response.json()
            
            # Логируем ответ
            self.logging_config.log_api_response(response.status_code, response_data)
            
            return response_data
        except requests.RequestException as e:
            error_msg = f'Ошибка при получении расчета по ID: {str(e)}'
            self.logging_config.log_error(error_msg, e)
            raise 