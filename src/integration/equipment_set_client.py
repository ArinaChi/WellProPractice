import requests
from src.endpoints import EQUIPMENT_SET_LIST_ENDPOINT, EQUIPMENT_SET_DETAIL_ENDPOINT
from src.logging_config import LoggingConfig

class EquipmentSetClient:
    def __init__(self, api_url: str, jwt_token: str):
        self.api_url = api_url.rstrip('/')
        self.jwt_token = jwt_token
        self.session = requests.Session()
        self.session.headers.update({
            'Authorization': f'JWT {self.jwt_token}'
        })
        self.logging_config = LoggingConfig()

    def get_equipment_sets(self, wellbore_id: int, page=1, page_size=10, name=None):
        """
        Получить список комплектов оборудования для конкретного ствола скважины с поддержкой пагинации.
        
        Args:
            wellbore_id: ID ствола скважины
            page: Номер страницы (начиная с 1)
            page_size: Размер страницы
            name: Фильтр по названию комплекта
            
        Returns:
            dict с ключами: count, next, previous, results
        """
        url = self.api_url + EQUIPMENT_SET_LIST_ENDPOINT
        params = {
            'wellbore': wellbore_id,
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
            error_msg = f'Ошибка при получении списка комплектов оборудования: {str(e)}'
            self.logging_config.log_error(error_msg, e)
            raise 

    def get_equipment_set_by_id(self, equipment_set_id: int):
        """
        Получить информацию о комплекте оборудования по его ID.
        Args:
            equipment_set_id: ID комплекта оборудования
        Returns:
            dict: Информация о комплекте оборудования
        """
        url = self.api_url + EQUIPMENT_SET_DETAIL_ENDPOINT.format(id=equipment_set_id)
        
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
            error_msg = f'Ошибка при получении информации о комплекте оборудования: {str(e)}'
            self.logging_config.log_error(error_msg, e)
            raise 

    def patch_equipment_set_down_work(self, equipment_set_id: int, wellbore_id: int, down_work: int):
        """
        Обновить параметр down_work комплекта оборудования через PATCH /equipmentset/{ID}/
        Args:
            equipment_set_id: ID комплекта оборудования
            wellbore_id: ID ствола скважины
            down_work: новое значение down_work
        Returns:
            dict: обновлённая информация о комплекте оборудования
        """
        url = self.api_url + EQUIPMENT_SET_DETAIL_ENDPOINT.format(id=equipment_set_id)
        payload = {
            'wellbore': wellbore_id,
            'down_work': down_work
        }
        
        # Логируем запрос
        self.logging_config.log_api_request('PATCH', url, data=payload, headers=self.session.headers)
        
        try:
            response = self.session.patch(url, json=payload)
            response.raise_for_status()
            response_data = response.json()
            
            # Логируем ответ
            self.logging_config.log_api_response(response.status_code, response_data)
            
            return response_data
        except requests.RequestException as e:
            error_msg = f'Ошибка при обновлении параметра down_work: {str(e)}'
            self.logging_config.log_error(error_msg, e)
            raise 