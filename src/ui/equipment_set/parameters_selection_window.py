from PyQt6.QtWidgets import (
    QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox, QFileDialog
)
from PyQt6.QtCore import Qt, QThread
import shutil

import re
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, Border, Side
from openpyxl.utils import get_column_letter

import pandas as pd
import ast

from openpyxl import Workbook
from openpyxl.styles import Font, Alignment
from openpyxl.utils.dataframe import dataframe_to_rows
from openpyxl.utils import get_column_letter

import io

import os
import tempfile
from PyQt6.QtWidgets import QFileDialog
from src.core.calculation_processor import CalculationProcessor

class ParametersSelectionWindow(QWidget):
    def __init__(self, down_work_default: int, length_limit: int, on_execute=None, 
                 on_return_to_start=None):
        super().__init__()
        
        self.down_work_default = down_work_default
        self.length_limit = length_limit
        self.on_execute = on_execute
        self.on_return_to_start = on_return_to_start
        self.setWindowTitle('Выбор параметров')
        self.setFixedSize(400, 360)  # Увеличиваем высоту для дополнительного поля
        self.calc_thread = None
        self.calc_worker = None
        self._init_ui()

##    def save_results_to_file(self):
##            file_path, _ = QFileDialog.getSaveFileName(
##                self, 
##                'Сохранить файл', 
##                'report.xlsx', 
##                'Excel Files (*.xlsx);;All Files (*)'
##            )
##
##            if file_path:
##                try:
##                    # Создаем процессор для генерации отчета
##                    processor = CalculationProcessor(self.api_url, self.jwt_token)
##                    
##                    # Генерируем Excel отчет
##                    excel_data = processor.generate_excel_report()
##                    
##                    # Сохраняем в файл
##                    with open(file_path, 'wb') as f:
##                        f.write(excel_data.getvalue())
##                    
##                    QMessageBox.information(self, 'Успех', f'Результаты сохранены в {file_path}')
##                    
##                except Exception as e:
##                    QMessageBox.critical(self, 'Ошибка', f'Не удалось сохранить файл: {str(e)}')

    def _init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(10)
        layout.setContentsMargins(15, 15, 15, 15)

        # Длина компоновки (информационное поле)
        length_layout = QHBoxLayout()
        length_label = QLabel('Длина компоновки:')
        self.length_display = QLabel(f'{self.length_limit} м')
        self.length_display.setStyleSheet('QLabel { background-color: #f0f0f0; padding: 2px 5px; border: 1px solid #ccc; }')
        self.length_display.setFixedHeight(25)  # Устанавливаем фиксированную высоту
        length_layout.addWidget(length_label)
        length_layout.addWidget(self.length_display)
        layout.addLayout(length_layout)

        # Начало интервала спуска
        start_interval_layout = QHBoxLayout()
        start_interval_label = QLabel('Начало интервала спуска:')
        self.start_interval_input = QLineEdit(str(self.down_work_default))
        self.start_interval_input.setFixedHeight(25)  # Устанавливаем фиксированную высоту
        self.start_interval_input.setPlaceholderText("Введите значение")
        start_interval_unit = QLabel('м')
        start_interval_layout.addWidget(start_interval_label)
        start_interval_layout.addWidget(self.start_interval_input)
        start_interval_layout.addWidget(start_interval_unit)
        layout.addLayout(start_interval_layout)

        # Конец интервала спуска
        end_interval_layout = QHBoxLayout()
        end_interval_label = QLabel('Конец интервала спуска:')
        self.end_interval_input = QLineEdit(str(self.length_limit))
        self.end_interval_input.setFixedHeight(25)  # Устанавливаем фиксированную высоту
        self.end_interval_input.setPlaceholderText("Введите значение")
        end_interval_unit = QLabel('м')
        end_interval_layout.addWidget(end_interval_label)
        end_interval_layout.addWidget(self.end_interval_input)
        end_interval_layout.addWidget(end_interval_unit)
        layout.addLayout(end_interval_layout)

        # Шаг спуска
        step_layout = QHBoxLayout()
        step_label = QLabel('Шаг спуска:')
        self.step_input = QLineEdit('1.0')
        self.step_input.setFixedHeight(25)  # Устанавливаем фиксированную высоту
        self.step_input.setPlaceholderText("Введите значение")
        step_unit = QLabel('м')
        step_layout.addWidget(step_label)
        step_layout.addWidget(self.step_input)
        step_layout.addWidget(step_unit)
        layout.addLayout(step_layout)

        # Кнопка выполнить
        self.execute_btn = QPushButton('Выполнить')
        self.execute_btn.clicked.connect(self.try_execute)
        layout.addWidget(self.execute_btn)

        # Прогресс-бар (текст)
        self.progress_label = QLabel('')
        self.progress_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.progress_label)
        # Кнопка "Сохранить в файл" (скрыта по умолчанию)
        self.save_btn = QPushButton('Сохранить в файл')
        self.save_btn.setVisible(False)
        self.save_btn.clicked.connect(self.save_results_to_file)
        layout.addWidget(self.save_btn)
        
        # Кнопка "Вернуться в начало"
        self.return_btn = QPushButton('Вернуться в начало')
        self.return_btn.clicked.connect(self.return_to_start)
        layout.addWidget(self.return_btn)
        
        self.setLayout(layout)

    def _double_validator(self):
        from PyQt6.QtGui import QDoubleValidator
        validator = QDoubleValidator()
        validator.setBottom(0.0)
        validator.setTop(999999.9)
        validator.setDecimals(3)
        validator.setNotation(QDoubleValidator.Notation.StandardNotation)
        return validator
    


    def try_execute(self):
        # Проверяем, что поля не пустые
        if not self.step_input.text().strip():
            self.show_error('Поле "Шаг спуска" не может быть пустым.')
            return
        if not self.start_interval_input.text().strip():
            self.show_error('Поле "Начало интервала спуска" не может быть пустым.')
            return
        if not self.end_interval_input.text().strip():
            self.show_error('Поле "Конец интервала спуска" не может быть пустым.')
            return
            
        try:
            step = float(self.step_input.text().strip().replace(',', '.'))
            start_interval = float(self.start_interval_input.text().strip().replace(',', '.'))
            end_interval = float(self.end_interval_input.text().strip().replace(',', '.'))
        except ValueError as e:
            self.show_error(f'Ошибка в числовых значениях. Убедитесь, что все поля содержат корректные числа.\n\nПопробуйте ввести значения в формате: 1.5, 2.75, 1000.0')
            return

        # Валидация
        if start_interval < 0:
            self.show_error('Начало интервала спуска не может быть отрицательным.')
            return
        if end_interval < 0:
            self.show_error('Конец интервала спуска не может быть отрицательным.')
            return
        if start_interval > end_interval:
            self.show_error('Начало интервала спуска не должно превышать конец интервала спуска.')
            return
        if end_interval > self.length_limit:
            self.show_error(f'Конец интервала спуска не должен превышать длину компоновки ({self.length_limit} м).')
            return
        if step <= 0:
            self.show_error('Шаг спуска должен быть больше нуля.')
            return
        if step > (end_interval - start_interval):
            self.show_error('Шаг спуска не должен превышать разность между концом и началом интервала.')
            return
        if step > self.length_limit:
            self.show_error(f'Шаг спуска не должен превышать длину компоновки ({self.length_limit} м).')
            return

        # Блокируем кнопку на время расчёта
        self.execute_btn.setEnabled(False)
        if self.on_execute:
            self.on_execute(step, start_interval, end_interval)
        # Не закрываем окно сразу!

    def show_error(self, msg):
        QMessageBox.critical(self, 'Ошибка', msg)

    def set_progress(self, n, m):
        self.progress_label.setText(f"итерация {n}/{m}")

    def start_calculation_thread(self, worker, thread):
        self.calc_worker = worker
        self.calc_thread = thread

    def closeEvent(self, event):
        # Корректно завершаем поток при закрытии окна
        if self.calc_thread and self.calc_thread.isRunning():
            self.calc_thread.quit()
            self.calc_thread.wait()
        super().closeEvent(event)

    def show_save_button(self):
        self.save_btn.setVisible(True)


    def save_results_to_file(self):
        file_path, _ = QFileDialog.getSaveFileName(self, 'Сохранить файл', 'report.xlsx', 'Text Files (*.txt);;All Files (*)')

        if file_path:
            try:
                shutil.copyfile('report.xlsx', file_path)
                QMessageBox.information(self, 'Успех', f'Результаты сохранены в {file_path}')
            except Exception as e:
                QMessageBox.critical(self, 'Ошибка', f'Не удалось сохранить файл: {e}')
        




    
    def return_to_start(self):
        """Обработчик нажатия кнопки 'Вернуться в начало'"""
        if self.on_return_to_start:
            self.on_return_to_start()
        self.close()







