from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QListWidget, QPushButton, QLabel, QMessageBox, QLineEdit
)
from PyQt6.QtCore import Qt
from src.integration.wellbores_client import WellboresClient

class WellboresWindow(QWidget):
    def __init__(self, api_url, jwt_token, well_id, on_wellbore_selected=None):
        super().__init__()
        self.api_url = api_url
        self.jwt_token = jwt_token
        self.well_id = well_id
        self.on_wellbore_selected = on_wellbore_selected
        self.client = WellboresClient(api_url, jwt_token)
        self.page_size = 10
        self.page = 1
        self.total = 0
        self.name_filter = None
        self.setWindowTitle('Выбор ствола скважины')
        self._list_height_set = False
        self._init_ui()
        self.load_wellbores()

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

        label = QLabel('Список стволов скважины:')
        layout.addWidget(label)
        self.list_widget = QListWidget()
        self.list_widget.itemDoubleClicked.connect(self.select_wellbore)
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

    def load_wellbores(self):
        try:
            data = self.client.get_wellbores(well_id=self.well_id, page=self.page, page_size=self.page_size, name=self.name_filter)
            self.total = data.get('count', 0)
            self.list_widget.clear()
            for wellbore in data.get('results', []):
                name = wellbore.get('name', 'Без названия')
                item_id = wellbore.get('id')
                self.list_widget.addItem(name)
                self.list_widget.item(self.list_widget.count()-1).setData(Qt.ItemDataRole.UserRole, item_id)
            self.update_pagination(data)
            self._adjust_list_height()
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка загрузки стволов скважины: {str(e)}')

    def update_pagination(self, data):
        total_pages = (self.total + self.page_size - 1) // self.page_size if self.page_size else 1
        self.page_label.setText(f'Страница {self.page} из {total_pages}')
        self.prev_btn.setEnabled(self.page > 1)
        self.next_btn.setEnabled(data.get('next') is not None)

    def prev_page(self):
        if self.page > 1:
            self.page -= 1
            self.load_wellbores()

    def next_page(self):
        total_pages = (self.total + self.page_size - 1) // self.page_size if self.page_size else 1
        if self.page < total_pages:
            self.page += 1
            self.load_wellbores()

    def select_wellbore(self, item):
        wellbore_id = item.data(Qt.ItemDataRole.UserRole)
        if self.on_wellbore_selected:
            self.on_wellbore_selected(wellbore_id)
        self.close()

    def apply_filter(self):
        self.name_filter = self.filter_input.text().strip() or None
        self.page = 1
        self.load_wellbores() 