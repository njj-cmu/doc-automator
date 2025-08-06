from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton,
    QFileDialog, QLineEdit, QLabel, QMessageBox
)

from PyQt6.QtCore import pyqtSignal


class LeftNav(QWidget):

    switch_index = pyqtSignal(int)

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        ack_button = QPushButton("Generate Acknowledgement")
        research_button = QPushButton("Generate Research Paper")
        commu_button = QPushButton("Generate Commu-Letter")

        layout.addWidget(ack_button)
        # layout.addWidget(att_button)
        layout.addWidget(research_button)
        layout.addWidget(commu_button)

        layout.setSpacing(10)

        self.setLayout(layout)

