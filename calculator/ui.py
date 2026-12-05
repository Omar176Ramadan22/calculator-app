# The window of the calculator: display, buttons and history list.

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from calculator.engine import CalcError, calculate

BUTTONS = [
    ["C", "(", ")", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "−"],
    ["1", "2", "3", "+"],
    ["%", "0", ".", "="],
]


class CalculatorWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calculator")
        self.resize(520, 420)
        self.just_calculated = False

        self.display = QLineEdit()
        self.display.setReadOnly(True)
        self.display.setAlignment(Qt.AlignRight)
        self.display.setStyleSheet("font-size: 28px; padding: 8px;")

        self.message = QLabel("")
        self.message.setStyleSheet("color: #c0392b;")

        grid = QGridLayout()
        for row, labels in enumerate(BUTTONS):
            for col, label in enumerate(labels):
                button = QPushButton(label)
                button.setMinimumSize(60, 50)
                button.setStyleSheet("font-size: 18px;")
                button.clicked.connect(lambda checked=False, text=label: self.press(text))
                grid.addWidget(button, row, col)

        left = QVBoxLayout()
        left.addWidget(self.display)
        left.addWidget(self.message)
        left.addLayout(grid)

        self.history = QListWidget()
        self.history.setMaximumWidth(180)
        self.history.itemClicked.connect(self.use_history_item)

        right = QVBoxLayout()
        right.addWidget(QLabel("History"))
        right.addWidget(self.history)

        main = QHBoxLayout(self)
        main.addLayout(left)
        main.addLayout(right)

    def press(self, text):
        self.message.setText("")
        if text == "C":
            self.display.setText("")
        elif text == "=":
            self.calculate_now()
        else:
            # After a result, typing a number starts fresh,
            # but typing an operator keeps going from the result.
            if self.just_calculated and (text.isdigit() or text in ".("):
                self.display.setText("")
            self.display.setText(self.display.text() + text)
        self.just_calculated = text == "="

    def calculate_now(self):
        expression = self.display.text()
        if expression == "":
            return
        try:
            result = calculate(expression)
        except CalcError as error:
            self.message.setText(str(error))
            return
        self.history.insertItem(0, expression + " = " + result)
        self.display.setText(result)

    def use_history_item(self, item):
        result = item.text().split(" = ")[-1]
        self.display.setText(result)
        self.just_calculated = True

    def keyPressEvent(self, event):
        key = event.key()
        text = event.text()
        if key in (Qt.Key_Return, Qt.Key_Enter) or text == "=":
            self.press("=")
        elif key == Qt.Key_Backspace:
            self.display.setText(self.display.text()[:-1])
        elif key in (Qt.Key_Escape, Qt.Key_Delete):
            self.press("C")
        elif text == "*":
            self.press("×")
        elif text == "/":
            self.press("÷")
        elif text == "-":
            self.press("−")
        elif text != "" and text in "0123456789.+()%":
            self.press(text)
        else:
            super().keyPressEvent(event)
