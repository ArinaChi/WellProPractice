import requests
from src.endpoints import FINAL_CALC_ENDPOINT
from src.logging_config import LoggingConfig

class FinalApiClient:
    def __init__(self, api_url: str, jwt_token: str):
        self.api_url = api_url.rstrip('/')
        self.jwt_token = jwt_token
        self.session = requests.Session()
        self.session.headers.update({
            'Authorization': f'JWT {self.jwt_token}',
            'Content-Type': 'application/json'
        })
        self.logging_config = LoggingConfig()

    def send_final_calc(self, code: int, wellbore_id: int, equipment_set_id: int, input_data: dict, input_data_overrides: dict = None):
        """
        Отправляет итоговый расчет на API.
        Args:
            code: Код расчета (обычно 2)
            wellbore_id: ID ствола скважины
            equipment_set_id: ID комплекта оборудования
            input_data: Словарь с исходными данными для расчета
            input_data_overrides: Словарь с изменениями для input_data (опционально)
        Returns:
            dict: Ответ API
        """
        url = self.api_url + FINAL_CALC_ENDPOINT

        data_to_send = input_data.copy()
        if input_data_overrides:
            data_to_send.update(input_data_overrides)

        payload = {
            'code': code,
            'wellbore': wellbore_id,
            'equipment_set': equipment_set_id,
            'input_data': data_to_send
        }
        
        # Логируем запрос
        self.logging_config.log_api_request('POST', url, data=payload, headers=self.session.headers)
        
        try:
            response = self.session.post(url, json=payload)
            response.raise_for_status()
            response_data = response.json()
            
            # Логируем ответ
            self.logging_config.log_api_response(response.status_code, response_data)
            
            return response_data
        except requests.RequestException as e:
            error_msg = f'Ошибка при отправке итогового расчета: {str(e)}'
            self.logging_config.log_error(error_msg, e)
            raise