import os
import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import QObject, QThread, pyqtSignal
from src.config import Config
from src.logging_config import LoggingConfig
from src.ui.auth.login_window import LoginWindow
from src.ui.fields.fields_window import FieldsWindow
from src.ui.wells.wells_window import WellsWindow
from src.ui.wellbores.wellbores_window import WellboresWindow
from src.ui.equipment_set.equipment_set_window import EquipmentSetWindow
from src.ui.equipment_set.parameters_selection_window import ParametersSelectionWindow
from src.integration.equipment_set_client import EquipmentSetClient
from src.core.calculation_processor import CalculationProcessor

class CalculationWorker(QObject):
    progress = pyqtSignal(int, int)  # n, m
    finished = pyqtSignal(str)
    def __init__(self, processor, field_id, well_id, wellbore_id, equipment_set_id, step, start_interval, end_interval, output_path):
        super().__init__()
        self.processor = processor
        self.field_id = field_id
        self.well_id = well_id
        self.wellbore_id = wellbore_id
        self.equipment_set_id = equipment_set_id
        self.step = step
        self.start_interval = start_interval
        self.end_interval = end_interval
        self.output_path = output_path
    def run(self):
        def progress_callback(n, m):
            self.progress.emit(n, m)
        self.processor.execute_calculations_iterative(
            field_id=self.field_id,
            well_id=self.well_id,
            wellbore_id=self.wellbore_id,
            equipment_set_id=self.equipment_set_id,
            step=self.step,
            start_interval=self.start_interval,
            end_interval=self.end_interval,
            output_path=self.output_path,
            progress_callback=progress_callback
        )
        self.finished.emit(self.output_path)

if __name__ == "__main__":
    # Инициализируем систему логирования
    try:
        logging_config = LoggingConfig()
    except Exception as e:
        print(f"Предупреждение: Не удалось инициализировать логирование: {e}")
        logging_config = None
    
    # Удаляем файл results.txt при запуске приложения
    try:
        if os.path.exists("results.txt"):
            os.remove("results.txt")
            if logging_config:
                logging_config.log_info("Файл results.txt очищен при запуске")
    except Exception as e:
        error_msg = f"Не удалось удалить results.txt: {e}"
        if logging_config:
            logging_config.log_error(error_msg)
        print(error_msg)
    
    app = QApplication(sys.argv)
    config = Config()
    fields_window_ref = {}
    wells_window_ref = {}
    wellbores_window_ref = {}
    equipment_set_window_ref = {}
    parameters_window_ref = {}
    current_jwt_token = None
    selected_ids = {
        'field_id': None,
        'well_id': None,
        'wellbore_id': None,
        'equipment_set_id': None
    }
    def open_fields_window(jwt_token):
        global current_jwt_token
        current_jwt_token = jwt_token
        fields_window_ref['window'] = FieldsWindow(config.api_url, jwt_token, on_field_selected=open_wells_window)
        fields_window_ref['window'].show()
    
    def return_to_start():
        """Возврат в начало приложения - открывает окно выбора месторождений"""
        # Закрываем все открытые окна
        for window_ref in [fields_window_ref, wells_window_ref, wellbores_window_ref, equipment_set_window_ref, parameters_window_ref]:
            if 'window' in window_ref and window_ref['window']:
                window_ref['window'].close()
                window_ref['window'] = None
        
        # Сбрасываем выбранные ID
        selected_ids.update({
            'field_id': None,
            'well_id': None,
            'wellbore_id': None,
            'equipment_set_id': None
        })
        
        # Открываем окно выбора месторождений (если есть токен)
        if current_jwt_token:
            open_fields_window(current_jwt_token)
        else:
            # Если токена нет, открываем окно авторизации
            login_window = LoginWindow(config, on_success=open_fields_window)
            login_window.show()
    
    def execute_calculations_with_params(equipment_set_id):
        selected_ids['equipment_set_id'] = equipment_set_id
        client = EquipmentSetClient(config.api_url, current_jwt_token)
        equipment_set = client.get_equipment_set_by_id(equipment_set_id)
        down_work = equipment_set.get('down_work', 1)
        length = equipment_set.get('length', 1)
        
        def on_params_selected(step, start_interval, end_interval):
            print(f"Выбран шаг спуска: {step}, начало интервала: {start_interval}, конец интервала: {end_interval}")
            processor = CalculationProcessor(config.api_url, current_jwt_token)
            output_path = "results.txt"
            parameters_window = parameters_window_ref['window']
            # --- QThread запуск ---
            thread = QThread()
            worker = CalculationWorker(
                processor,
                selected_ids['field_id'],
                selected_ids['well_id'],
                selected_ids['wellbore_id'],
                selected_ids['equipment_set_id'],
                step,
                start_interval,
                end_interval,
                output_path
            )
            worker.moveToThread(thread)
            worker.progress.connect(parameters_window.set_progress)
            def on_finished(path):
                print(f"Расчеты завершены. Результаты в {path}")
                parameters_window.execute_btn.setEnabled(True)
                parameters_window.show_save_button()
                thread.quit()
                thread.wait()
            worker.finished.connect(on_finished)
            thread.started.connect(worker.run)
            parameters_window.start_calculation_thread(worker, thread)
            thread.start()

        parameters_window_ref['window'] = ParametersSelectionWindow(
                down_work_default=float(down_work) if down_work is not None else 1.0,
                length_limit=float(length) if length is not None else 1.0,
                on_execute=on_params_selected,
                on_return_to_start=return_to_start,
                api_url=config.api_url,  # Добавляем параметры
                jwt_token=current_jwt_token  # Добавляем параметры
            )

        parameters_window_ref['window'].show()
    def open_equipment_set_window(wellbore_id):
        selected_ids['wellbore_id'] = wellbore_id
        equipment_set_window_ref['window'] = EquipmentSetWindow(
            config.api_url,
            current_jwt_token,
            wellbore_id,
            on_calculations_requested=execute_calculations_with_params
        )
        equipment_set_window_ref['window'].show()
    def open_wellbores_window(well_id):
        selected_ids['well_id'] = well_id
        wellbores_window_ref['window'] = WellboresWindow(config.api_url, current_jwt_token, well_id, on_wellbore_selected=open_equipment_set_window)
        wellbores_window_ref['window'].show()
    def open_wells_window(field_id):
        selected_ids['field_id'] = field_id
        wells_window_ref['window'] = WellsWindow(config.api_url, current_jwt_token, field_id, on_well_selected=open_wellbores_window)
        wells_window_ref['window'].show()
    
    login_window = LoginWindow(config, on_success=open_fields_window)
    login_window.show()
    sys.exit(app.exec()) 
