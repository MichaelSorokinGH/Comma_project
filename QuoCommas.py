import sys #управляет системными функциями, в тч завершением программы.
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QTextEdit, QPushButton, QLabel, QHBoxLayout, QTabWidget
from PyQt6.QtCore import Qt # содержит базовые классы, такие как Qt, определяющий константы для позиционирования.
import pyperclip #библиотека для работы с буфером обмена (копирование/вставка).
# PyQt6.QtWidgets обеспечивает компоненты GUI (кнопки, окна, надписи и т.д.).

class MainWindow(QWidget): #основные компоненты интерфейса, Наследует от QWidget — базового окна в PyQt.
    def __init__(self): #Конструктор __init__ Создает и настраивает интерфейс:
        super().__init__()
        self.setWindowTitle("Quotation Marks and commas") #наименование
        self.resize(300, 500) #размер окна

        self.tabs = QTabWidget()
        self.page1 = QWidget()
        self.page2 = SecondPage()  # Создаем второй виджет

        # Настройка первой вкладки
        self.setup_page1()

        # Добавляем вкладки
        self.tabs.addTab(self.page1, "QuotaCommas")
        self.tabs.addTab(self.page2, "UniqNum")


        layout = QVBoxLayout() #вертикальное расположение элементов.
        layout.addWidget(self.tabs)
        self.setLayout(layout) #присваивает созданный layout объекту текущей страницы, чтобы всё, что в нём, отображалось на этой вкладке.
    def setup_page1(self):
        layout = QVBoxLayout()
        self.label = QLabel("Введите серийные номера или DevEui :") #сообщение действий для пользователя
        layout.addWidget(self.label, alignment=Qt.AlignmentFlag.AlignCenter) #добавляет метку в layout, выравнивая её по центру.

        self.text_edit = QTextEdit() #многостренное текстовое поле для ввода.
        layout.addWidget(self.text_edit)

        btn_layout = QHBoxLayout() #горизонтальное расположение для двух кнопок.

#QPushButton — две кнопки:
#Первая вызывает generate_and_copy().
# вызывает copy_with_commas().
        btn1 = QPushButton("Скопировать с кавычками и запятыми")
        btn1.clicked.connect(self.generate_and_copy)
        btn_layout.addWidget(btn1)

        btn2 = QPushButton("Скопировать с запятыми")
        btn2.clicked.connect(self.copy_with_commas)
        btn_layout.addWidget(btn2)

        layout.addLayout(btn_layout)

        self.count_label = QLabel("") #отображение количества скопированных элементов.
        layout.addWidget(self.count_label)

        self.message_label = QLabel("") #сообщение о статусе операции ("Скопировано!").
        layout.addWidget(self.message_label)

        self.page1.setLayout(layout) #Компоненты добавляются в эти контейнеры (layout).
        # В конце setLayout() — применяем основной вертикальный layout.

    def add_colons_if_needed(self, value): #Проверяет длину строки.

        if len(value) == 16: #Если 16 символов, вставляет двоеточия между каждыми двумя символами.
            return ':'.join([value[i:i + 2] for i in range(0, 16, 2)])
        return value #Возвращает обработанную или исходную строку.

    def get_lines(self): #Получает содержимое текстового поля как список строк, разбивая по переносу строки.
        return self.text_edit.toPlainText().splitlines()

    def update_count(self, count=None): #Обновляет метку с количеством элементов.
        if count is None: #Если count не передан, считает строки текущего текста.
            count = len(self.get_lines())
        self.count_label.setText(f"Скопировано элементов: {count}")

    def generate_and_copy(self): #Обрабатывает все строки:
#Удаляет пробелы,
#В случае длины 16, вставляет двоеточия,
#Оборачивает каждую строку в кавычки,
#Собирает строки в одну, разделяя запятыми и переносами,
#Копирует в буфер,
#Обновляет счетчик и статусное сообщение.
        lines = self.get_lines()
        formatted = []
        for line in lines:
            line = line.strip()
            if line:
                line = self.add_colons_if_needed(line)
                formatted.append(f"'{line}'")
        result = ",\n".join(formatted)
        pyperclip.copy(result)
        self.update_count(len(formatted))
        self.message_label.setText("Скопировано!")

    def copy_with_commas(self): #Аналогично, но не оборачивает в кавычки.
#Просто вставляет двоеточия, объединяет запятыми.
        lines = self.get_lines()
        processed_lines = []
        for line in lines:
            line = line.strip()
            if line:
                line = self.add_colons_if_needed(line)
                processed_lines.append(line)
        result = ",\n".join(processed_lines)
        pyperclip.copy(result)
        self.update_count(len(processed_lines))
        self.message_label.setText("Скопировано!")


# Новый класс для второй страницы

class SecondPage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()

        # Ввод первого списка
        self.first_input_label = QLabel("Введите первый список:")
        self.first_input = QTextEdit()
        layout.addWidget(self.first_input_label)
        layout.addWidget(self.first_input)

        # Ввод второго списка
        self.second_input_label = QLabel("Введите второй список:")
        self.second_input = QTextEdit()
        layout.addWidget(self.second_input_label)
        layout.addWidget(self.second_input)

        # Кнопка для сравнения
        self.compare_button = QPushButton("Поиск")
        self.compare_button.clicked.connect(self.compare_and_show)
        layout.addWidget(self.compare_button)

        # Метка для результата
        self.result_label = QLabel("Результат")
        layout.addWidget(self.result_label, alignment=Qt.AlignmentFlag.AlignCenter)


        # Кнопка копирования результата
        self.copy_button = QPushButton("Копировать в буфер обмена")
        self.copy_button.clicked.connect(self.copy_result)
        layout.addWidget(self.copy_button)
        self.copy_button.setEnabled(False)  # изначально отключена

        self.setLayout(layout)

    def compare_and_show(self):
        # Получение списков
        list1 = self.first_input.toPlainText().splitlines()
        list2 = self.second_input.toPlainText().splitlines()

        # Поиск уникальных элементов
        unique_elements = list(set(list1) ^ set(list2))
        self.unique_elements_str = "\n".join(unique_elements)

        # Отображение результата
        self.result_label.setText("Уникальные элементы:\n" + self.unique_elements_str)
        self.copy_button.setEnabled(True)

    def copy_result(self):
        # Копирование результата
        pyperclip.copy(self.unique_elements_str)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

    #Основная часть if __name__ == "__main__":
#Создаёт приложениe QApplication.
#Создает и отображает окно MainWindow.
#Запускает цикл обработки событий app.exec() и завершает программу при закрытии окна.