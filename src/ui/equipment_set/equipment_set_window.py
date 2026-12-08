from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QListWidget, QPushButton, QLabel, QMessageBox, QLineEdit
)
from PyQt6.QtCore import Qt
from src.integration.equipment_set_client import EquipmentSetClient

class EquipmentSetWindow(QWidget):
    def __init__(self, api_url, jwt_token, wellbore_id, on_equipment_set_selected=None, on_calculations_requested=None):
        super().__init__()
        self.api_url = api_url
        self.jwt_token = jwt_token
        self.wellbore_id = wellbore_id
        self.on_equipment_set_selected = on_equipment_set_selected
        self.on_calculations_requested = on_calculations_requested
        self.client = EquipmentSetClient(api_url, jwt_token)
        self.page_size = 10
        self.page = 1
        self.total = 0
        self.name_filter = None
        self.setWindowTitle('Выбор комплекта оборудования')
        self._list_height_set = False
        self._init_ui()
        self.load_equipment_sets()

    def _init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(5)
        layout.setContentsMargins(10, 10, 10, 10)
        
        # Фильтр по названию
        filter_layout = QHBoxLayout()
        self.filter_input = QLineEdit()
        self.filter_input.setPlaceholderText('Фильтр по названию...')
        self.filter_btn = QPushButton('Поиск')
        self.filter_btn.clicked.connect(self.apply_filter)
        filter_layout.addWidget(self.filter_input)
        filter_layout.addWidget(self.filter_btn)
        layout.addLayout(filter_layout)

        label = QLabel('Список комплектов оборудования:')
        layout.addWidget(label)
        self.list_widget = QListWidget()
        self.list_widget.itemDoubleClicked.connect(self.select_equipment_set)
        layout.addWidget(self.list_widget)

        # Пагинация
        pag_layout = QHBoxLayout()
        self.prev_btn = QPushButton('Назад')
        self.prev_btn.clicked.connect(self.prev_page)
        self.next_btn = QPushButton('Вперёд')
        self.next_btn.clicked.connect(self.next_page)
        self.page_label = QLabel('')
        pag_layout.addWidget(self.prev_btn)
        pag_layout.addWidget(self.page_label)
        pag_layout.addWidget(self.next_btn)
        layout.addLayout(pag_layout)

        self.setLayout(layout)
        self._adjust_list_height()

    def _adjust_list_height(self):
        # Вызывается после инициализации и при изменении page_size
        # Считает высоту строки и выставляет высоту списка и окна
        # Если список пустой, используем типовую высоту строки
        row_height = self.list_widget.sizeHintForRow(0) if self.list_widget.count() > 0 else 24
        total_height = row_height * self.page_size + 2 * self.list_widget.frameWidth()
        self.list_widget.setMinimumHeight(total_height)
        self.list_widget.setMaximumHeight(total_height)
        # Пересчитываем высоту окна
        filter_height = self.filter_input.sizeHint().height()
        label_height = self.layout().itemAt(1).widget().sizeHint().height()
        pag_height = self.prev_btn.sizeHint().height()
        window_height = filter_height + label_height + total_height + pag_height + 50
        self.setFixedHeight(window_height)

    def load_equipment_sets(self):
        try:
            data = self.client.get_equipment_sets(wellbore_id=self.wellbore_id, page=self.page, page_size=self.page_size, name=self.name_filter)
            self.total = data.get('count', 0)
            self.list_widget.clear()
            for equipment_set in data.get('results', []):
                name = equipment_set.get('name', 'Без названия')
                item_id = equipment_set.get('id')
                self.list_widget.addItem(name)
                self.list_widget.item(self.list_widget.count()-1).setData(Qt.ItemDataRole.UserRole, item_id)
            self.update_pagination(data)
            self._adjust_list_height()
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка загрузки комплектов оборудования: {str(e)}')

    def update_pagination(self, data):
        total_pages = (self.total + self.page_size - 1) // self.page_size if self.page_size else 1
        self.page_label.setText(f'Страница {self.page} из {total_pages}')
        self.prev_btn.setEnabled(self.page > 1)
        self.next_btn.setEnabled(data.get('next') is not None)

    def prev_page(self):
        if self.page > 1:
            self.page -= 1
            self.load_equipment_sets()

    def next_page(self):
        total_pages = (self.total + self.page_size - 1) // self.page_size if self.page_size else 1
        if self.page < total_pages:
            self.page += 1
            self.load_equipment_sets()

    def select_equipment_set(self, item):
        equipment_set_id = item.data(Qt.ItemDataRole.UserRole)
        if self.on_calculations_requested:
            # Запускаем расчеты вместо простого выбора
            self.on_calculations_requested(equipment_set_id)
        elif self.on_equipment_set_selected:
            # Fallback для обратной совместимости
            self.on_equipment_set_selected(equipment_set_id)
        self.close()

    def apply_filter(self):
        self.name_filter = self.filter_input.text().strip() or None
        self.page = 1
        self.load_equipment_sets() 