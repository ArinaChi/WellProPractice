# src/endpoints.py
"""
Содержит все используемые эндпоинты WellPro API для централизованного доступа.
"""

# Эндпоинт для авторизации (JWT)
JWT_AUTH_ENDPOINT = '/api/v1/accounts/jwt/create/'

# Эндпоинт для получения месторождений
FIELDS_LIST_ENDPOINT = '/api/v1/fields/'

# Эндпоинт для получения скважин
WELLS_LIST_ENDPOINT = '/api/v1/wells/'

# Эндпоинт для получения стволов скважин
WELLBORES_LIST_ENDPOINT = '/api/v1/wellbores/'

# Эндпоинт для получения комплектов оборудования
EQUIPMENT_SET_LIST_ENDPOINT = '/api/v1/equipmentset/'

# Эндпоинт для получения расчетов
CALCULATIONS_LIST_ENDPOINT = '/api/v1/calculations/'

# Эндпоинт для итогового расчета
FINAL_CALC_ENDPOINT = '/api/v1/calc/'

# Эндпоинт для получения информации о комплекте оборудования по ID
EQUIPMENT_SET_DETAIL_ENDPOINT = '/api/v1/equipmentset/{id}/'

# Эндпоинт для получения расчёта по ID
CALCULATION_DETAIL_ENDPOINT = '/api/v1/calculations/{id}/'

# Здесь будут добавляться другие эндпоинты по мере необходимости