import io
import logging
from src.integration.calculations_client import CalculationsClient
from src.integration.final_api_client import FinalApiClient
from src.integration.equipment_set_client import EquipmentSetClient
from src.logging_config import LoggingConfig

import os

class CalculationProcessor:
    def __init__(self, api_url: str, jwt_token: str):
        self.api_url = api_url
        self.jwt_token = jwt_token
        self.client = CalculationsClient(api_url, jwt_token)
        self.final_client = FinalApiClient(api_url, jwt_token)
        self.logger = logging.getLogger(__name__)
        self.logging_config = LoggingConfig()

    def execute_calculations(self, field_id: int, well_id: int, wellbore_id: int, equipment_set_id: int):
        """
        Выполняет расчеты с заданными параметрами и отправляет итоговый запрос.
        """
        try:
            self.logger.info(f"Начинаем выполнение расчетов для: field={field_id}, well={well_id}, wellbore={wellbore_id}, equip={equipment_set_id}")
            print(f"Начинаем выполнение расчетов для: field={field_id}, well={well_id}, wellbore={wellbore_id}, equip={equipment_set_id}")
            # Получаем данные от API расчетов
            result = self.client.get_calculations(
                field_id=field_id,
                well_id=well_id,
                wellbore_id=wellbore_id,
                equipment_set_id=equipment_set_id
            )
            # Берем первый расчет (или None)
            calculation = result.get('results', [{}])[0]
            code = calculation.get('code', 2)
            wellbore = calculation.get('wellbore', wellbore_id)
            equipment_set = calculation.get('equipment_set', equipment_set_id)
            input_data = calculation.get('input_data', {})
            print("\n=== ОТПРАВКА ИТОГОВОГО ЗАПРОСА /api/v1/calc/ ===")
            print(f"code: {code}, wellbore: {wellbore}, equipment_set: {equipment_set}")
            print(f"input_data: {input_data}")
            # Отправляем итоговый расчет
            final_result = self.final_client.send_final_calc(
                code=code,
                wellbore_id=wellbore,
                equipment_set_id=equipment_set,
                input_data=input_data
            )
            print("\n=== ОТВЕТ ОТ /api/v1/calc/ ===")
            print(final_result)
            self.logger.info("Итоговый расчет выполнен успешно")
            return final_result
        except Exception as e:
            error_msg = f"Ошибка при выполнении расчетов: {str(e)}"
            self.logger.error(error_msg)
            print(f"ОШИБКА: {error_msg}")
            raise 

    def execute_calculations_iterative(self, field_id: int, well_id: int, wellbore_id: int, equipment_set_id: int, step: float, start_interval: float, end_interval: float, output_path: str, progress_callback=None):
        """
        Итеративно выполняет PATCH /equipmentset/{ID}/, POST /api/v1/calc/, затем сразу GET /calculations/{id}/ и пишет результат в файл.
        progress_callback(n, m) — n: текущая итерация, m: всего.
        """
        try:
            # Логируем начало расчета
            self.logging_config.log_calculation_start(field_id, well_id, wellbore_id, equipment_set_id, step, end_interval)
            
            equipment_client = EquipmentSetClient(self.api_url, self.jwt_token)
            # Получаем исходные данные для расчёта (input_data и др.)
            calc_result = self.client.get_calculations(
                field_id=field_id,
                well_id=well_id,
                wellbore_id=wellbore_id,
                equipment_set_id=equipment_set_id
            )
            calculation = calc_result.get('results', [{}])[0]
            code = calculation.get('code', 2)
            input_data = calculation.get('input_data', {})
            equipment_set = equipment_client.get_equipment_set_by_id(equipment_set_id)
            length = equipment_set.get('length', end_interval)
            down_work = start_interval
            iter_num = 1
            # Рассчитываем количество итераций: (конец - начало) / шаг, округляем вверх, + 1
            if step > 0:
                diff = end_interval - start_interval
                steps_needed = diff / step
                total_iters = int(steps_needed) + 1
                if steps_needed > int(steps_needed):  # Если есть дробная часть
                    total_iters += 1
            else:
                total_iters = 1
            
            with open(output_path, 'w', encoding='utf-8') as f:

                counter = 1
                while down_work <= end_interval and down_work <= length:
                    # Округляем down_work до 3 знаков после запятой для избежания ошибок округления
                    rounded_down_work = round(down_work, 3)
                    
                    # Логируем итерацию с округленным значением
                    self.logging_config.log_iteration(iter_num, total_iters, rounded_down_work)
                    
                    equipment_client.patch_equipment_set_down_work(equipment_set_id, wellbore_id, rounded_down_work)
                    final_result = self.final_client.send_final_calc(
                        code=code,
                        wellbore_id=wellbore_id,
                        equipment_set_id=equipment_set_id,
                        input_data=input_data
                    )
                    calculation_id = final_result.get('id')
                    if calculation_id is not None:
                        calc_detail = self.client.get_calculation_by_id(calculation_id)
                    else:
                        calc_detail = {'error': 'id not found in POST /calc/ response', 'post_response': final_result}


                    if counter == 1:
                        calc_results = calc_detail.get('calc_result', [])
                        well_equipment_info = calc_detail.get('well_equipmentset_info', [])
                        input_data_info = calc_detail.get('input_data', [])

                        # ------------------- 

                        # Словарь parameters1 содержит соответствия между параметрами расчета и их названиями на русском
                        parameters1 = {
                            'Месторождение': well_equipment_info.get('field_entry', {}).get('value'),
                            'Куст': well_equipment_info.get('cluster_entry', {}).get('value'),
                            'Скважина': well_equipment_info.get('well_entry', {}).get('value'),
                            'Ствол': well_equipment_info.get('wellbore_entry', {}).get('value'),
                            'Глубина забоя скважины': well_equipment_info.get('wellbore_depth', {}).get('value'),
                            'Итоговая глубина спуска инструмента': length,
                            'Шаг расчета': input_data_info.get('calculation_step', {}),
                            'Технологическая операция': well_equipment_info.get('equipment_set_desc', {}).get('value'),
                            'Коэффициент сопротивления': input_data_info.get('resistance_coefficient', {}),
                            'Условия проведения работ (бурение/КРС)': 'Нормальные',
                            'Осевая нагрузка на инструмент': input_data_info.get('load_PRI', {}),
                            'Частота вращения компоновки': input_data_info.get('rotation_frequency_equipmentset', {}),
                            'Частота вращения ЗД': input_data_info.get('rotation_frequency_ZD', {}),
                            'Скорость движения инструмента': input_data_info.get('tool_speed', {}),
                            'Крепость разрушаемого материала': input_data_info.get('fortress_rocks', {}),
                            'Интервал работы инструмента (до)': input_data_info.get('operation_interval_down', {}),
                            'Интервал работы инструмента (от)': input_data_info.get('operation_interval_up', {}),
                            'Плотность твёрдых частиц': input_data_info.get('rock_density', {}),
                            'Коэффициент запаса прочности (нормативный)': input_data_info.get('coefficient_reserve_strength', {}).get('coefficient_strength_muff'),
                            'Наличие циркуляции': 'Нет' if input_data_info.get('circulation', {}) == False else 'Да',
                            'Расход промывочной жидкости': input_data_info.get('drilling_fluid_consumption', {}),
                            'Плотность промывочной жидкости': input_data_info.get('drilling_mud_density', {}),
                            'Концентрация твёрдых частиц': input_data_info.get('sludge_concentration', {}),
                            'Затрубное давление на устье': input_data_info.get('external_pressure', {}),
                            'Перепад давления на ЗТС': input_data_info.get('pressure_drop_ZTS', {}),
                            'Перепад давления на ВЗД': input_data_info.get('pressure_drop_VZD', {}),
                            'Перепад давления на конце инструмента': input_data_info.get('pressure_drop_doloto', {}),
                        }
                        counter = 0
                        f.write(str(parameters1))
                        f.write("\n")

                    
                    f.write(f"итерация №{iter_num}\n")
                    # Фильтруем и форматируем вывод
                    filtered_output = self._format_calculation_results(calc_detail)
                    f.write(filtered_output)
                    f.write("------------------------------------\n")
                    if progress_callback:
                        progress_callback(iter_num, total_iters)
                    
                    # Проверяем, не превысит ли следующий шаг конец интервала
                    if down_work + step > end_interval:
                        # Если превысит, то последняя итерация будет с down_work = end_interval
                        if down_work < end_interval:
                            down_work = end_interval
                            iter_num += 1
                        else:
                            break
                    else:
                        down_work += step
                        iter_num += 1
                    
            
                        
            print(f"Результаты сохранены в {output_path}")
            self.logging_config.log_info(f"Расчет завершен. Результаты сохранены в {output_path}")
        except Exception as e:
            error_msg = f"Ошибка при итерационном расчёте: {str(e)}"
            self.logger.error(error_msg)
            self.logging_config.log_error(error_msg, e)
            print(f"ОШИБКА: {error_msg}")
            raise

    def _format_calculation_results(self, calc_detail: dict) -> str:
        """
        Форматирует и фильтрует результаты расчёта для записи в файл.
        Извлекает только указанные параметры из блоков "Растягивающая сила, баклинг-эффект и боковая сила", "Крутящий момент", "Изгибающий момент", "Расчет напряжений".
        Добавлено извлечение параметров Зенит и Азимут на каждой глубине.
        """
        output_lines = []
        
        # Проверяем наличие calc_result в ответе
        calc_results = calc_detail.get('calc_result', [])
        
        for block in calc_results:
            block_display_name = block.get('display_name')
            
            # Фильтруем только нужные блоки
            if block_display_name in ["Растягивающая сила, баклинг-эффект и боковая сила", "Крутящий момент", "Изгибающий момент", "Расчет напряжений"]:
                output_lines.append(f"  {block_display_name}:")
                
                # Обрабатываем результаты для каждой глубины
                for depth_result in block.get('result', []):
                    # Извлекаем глубину, зенит и азимут из заголовка
                    depth = None
                    zenith = None
                    azimuth = None
                    
                    if depth_result.get('header'):
                        for h in depth_result['header']:
                            if h.get('title', {}).get('type') == 'depth':
                                depth = h['title']['value']
                            if h.get('subtitle', {}).get('type') == 'corner':
                                if 'Зенит' in h['subtitle']['text']:
                                    zenith = h['subtitle']['value']
                                elif 'Азимут' in h['subtitle']['text']:
                                    azimuth = h['subtitle']['value']
                    
                    if depth is not None:
                        output_lines.append(f"    Глубина: {depth} м")
                        if zenith is not None:
                            output_lines.append(f"    Зенит: {zenith}°")
                        if azimuth is not None:
                            output_lines.append(f"    Азимут: {azimuth}°")
                    
                    # Извлекаем параметры
                    for param in depth_result.get('result', []):
                        param_display_name = param.get('display_name')
                        value = param.get('value', '-')
                        symbol = param.get('symbol', '')
                        output_lines.append(f"      {param_display_name}: {value} {symbol}")
        
        return "\n".join(output_lines)

