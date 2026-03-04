import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QLabel, QLineEdit,
    QPushButton, QWidget, QVBoxLayout, QFormLayout,
    QMessageBox, QRadioButton, QButtonGroup
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont


class BMICalculator(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("BMI Calculator")
        self.setFixedSize(400, 350)

        self.initUI()
        self.createMenu()

    def initUI(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout()
        form_layout = QFormLayout()

        # Weight
        self.weight_input = QLineEdit()
        self.weight_input.setPlaceholderText("Enter weight")
        form_layout.addRow("Weight:", self.weight_input)

        # Height
        self.height_input = QLineEdit()
        self.height_input.setPlaceholderText("Enter height")
        form_layout.addRow("Height:", self.height_input)

        # Units
        self.metric_radio = QRadioButton("Metric (kg, cm)")
        self.imperial_radio = QRadioButton("Imperial (lb, inches)")
        self.metric_radio.setChecked(True)

        self.unit_group = QButtonGroup()
        self.unit_group.addButton(self.metric_radio)
        self.unit_group.addButton(self.imperial_radio)

        # Button
        self.calculate_button = QPushButton("Calculate BMI")
        self.calculate_button.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                padding: 8px;
                font-size: 14px;
                border-radius: 6px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """)
        self.calculate_button.clicked.connect(self.calculate_bmi)

        # Result
        self.result_label = QLabel("BMI: --")
        self.result_label.setFont(QFont("Arial", 16))
        self.result_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.status_label = QLabel("Status: --")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Add layouts
        main_layout.addLayout(form_layout)
        main_layout.addWidget(self.metric_radio)
        main_layout.addWidget(self.imperial_radio)
        main_layout.addWidget(self.calculate_button)
        main_layout.addWidget(self.result_label)
        main_layout.addWidget(self.status_label)

        central_widget.setLayout(main_layout)

    def createMenu(self):
        menu_bar = self.menuBar()

        file_menu = menu_bar.addMenu("File")

        clear_action = file_menu.addAction("Clear")
        clear_action.triggered.connect(self.clear_fields)

        exit_action = file_menu.addAction("Exit")
        exit_action.triggered.connect(self.close)

        help_menu = menu_bar.addMenu("Help")

        help_action = help_menu.addAction("How to Use")
        help_action.triggered.connect(self.show_help)

    def calculate_bmi(self):
        if not self.weight_input.text() or not self.height_input.text():
            QMessageBox.warning(self, "Error", "Please fill in all fields.")
            return

        try:
            weight = float(self.weight_input.text())
            height = float(self.height_input.text())

            if weight <= 0 or height <= 0:
                raise ValueError

            if self.metric_radio.isChecked():
                # If user enters height in cm (like 170), convert to meters
                if height > 3:
                    height = height / 100
                bmi = weight / (height ** 2)
            else:
                bmi = 703 * weight / (height ** 2)

            self.result_label.setText(f"BMI: {bmi:.2f}")
            status = self.get_bmi_status(bmi)
            self.status_label.setText(f"Status: {status}")

        except ValueError:
            QMessageBox.warning(self, "Error", "Enter valid positive numbers.")

    def get_bmi_status(self, bmi):
        if bmi < 18.5:
            self.status_label.setStyleSheet("color: blue;")
            return "Underweight"
        elif 18.5 <= bmi < 25:
            self.status_label.setStyleSheet("color: green;")
            return "Normal"
        elif 25 <= bmi < 30:
            self.status_label.setStyleSheet("color: orange;")
            return "Overweight"
        else:
            self.status_label.setStyleSheet("color: red;")
            return "Obese"

    def clear_fields(self):
        self.weight_input.clear()
        self.height_input.clear()
        self.result_label.setText("BMI: --")
        self.status_label.setText("Status: --")
        self.status_label.setStyleSheet("")

    def show_help(self):
        QMessageBox.information(
            self,
            "How to Use",
            "1. Enter weight.\n"
            "2. Enter height (cm for metric).\n"
            "3. Choose unit system.\n"
            "4. Click Calculate BMI."
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = BMICalculator()
    window.show()
    sys.exit(app.exec())