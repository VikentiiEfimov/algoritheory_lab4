import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QTabWidget, QLabel, QLineEdit, QPushButton, QTextEdit, QMessageBox
)
from tasks import get_first_abs_values, get_passwords, get_first_three_products


class Lab4App(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Лабораторная работа №4 — Вариант 3")
        self.resize(550, 400)

        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)

        self.init_tab1()
        self.init_tab2()
        self.init_tab3()

    def show_error(self, message: str):
        QMessageBox.critical(self, "Ошибка ввода", message)

    def init_tab1(self):
        tab = QWidget()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Генератор модулей чисел в диапазоне [a; b] (a < b). Вывод первых 4:"))

        input_layout = QHBoxLayout()
        self.input_a = QLineEdit()
        self.input_a.setPlaceholderText("Число a (например, -5)")
        self.input_b = QLineEdit()
        self.input_b.setPlaceholderText("Число b (например, 2)")
        input_layout.addWidget(self.input_a)
        input_layout.addWidget(self.input_b)
        layout.addLayout(input_layout)

        btn = QPushButton("Сгенерировать")
        btn.clicked.connect(self.run_task1)
        layout.addWidget(btn)

        self.output_tab1 = QTextEdit()
        self.output_tab1.setReadOnly(True)
        layout.addWidget(self.output_tab1)

        tab.setLayout(layout)
        self.tabs.addTab(tab, "Задание 1 (Модули)")

    def run_task1(self):
        try:
            a = int(self.input_a.text().strip())
            b = int(self.input_b.text().strip())
            res = get_first_abs_values(a, b, limit=4)
            self.output_tab1.setText(f"Результат (первые <= 4 значений):\n{res}")
        except ValueError as e:
            self.show_error(f"Некорректные данные: {e}")

    def init_tab2(self):
        tab = QWidget()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Генерация случайных паролей длиной 12 символов (первые 5):"))

        btn = QPushButton("Сгенерировать 5 паролей")
        btn.clicked.connect(self.run_task2)
        layout.addWidget(btn)

        self.output_tab2 = QTextEdit()
        self.output_tab2.setReadOnly(True)
        layout.addWidget(self.output_tab2)

        tab.setLayout(layout)
        self.tabs.addTab(tab, "Задание 2 (Пароли)")

    def run_task2(self):
        try:
            passwords = get_passwords(count=5, length=12)
            self.output_tab2.setText("\n".join(passwords))
        except Exception as e:
            self.show_error(str(e))

    def init_tab3(self):
        tab = QWidget()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Введите два списка целых чисел через пробел (вывод первых 3 произведений):"))

        self.input_list1 = QLineEdit()
        self.input_list1.setPlaceholderText("Список 1 (например: 2 4 6 8)")
        self.input_list2 = QLineEdit()
        self.input_list2.setPlaceholderText("Список 2 (например: 3 5 7 9)")
        layout.addWidget(self.input_list1)
        layout.addWidget(self.input_list2)

        btn = QPushButton("Вычислить (zip + map + next)")
        btn.clicked.connect(self.run_task3)
        layout.addWidget(btn)

        self.output_tab3 = QTextEdit()
        self.output_tab3.setReadOnly(True)
        layout.addWidget(self.output_tab3)

        tab.setLayout(layout)
        self.tabs.addTab(tab, "Задание 3 (zip & map)")

    def run_task3(self):
        try:
            l1 = [int(x) for x in self.input_list1.text().strip().split()]
            l2 = [int(x) for x in self.input_list2.text().strip().split()]
            res = get_first_three_products(l1, l2)
            self.output_tab3.setText(f"Первые 3 произведения:\n{res}")
        except ValueError as e:
            self.show_error(f"Ошибка: {e}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Lab4App()
    window.show()
    sys.exit(app.exec())

