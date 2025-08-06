from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QGridLayout, QLabel, QLineEdit, QPushButton, QComboBox)
from datasets.units import COLLEGES, ROOMS


class AcknowledgementUI(QWidget):

    def __init__(self):
        super().__init__()

        main_layout = QVBoxLayout()
        self.form_layout = QGridLayout()
        self.buttons_layout = QGridLayout()

        # Set Form Fields
        self.college_label = QLabel("College")
        self.college = QComboBox()
        self.college.addItems(COLLEGES.values())

        self.course_code_label = QLabel("Course Code")
        self.course_code = QLineEdit()

        self.faculty_label = QLabel("Faculty")
        self.faculty = QLineEdit()

        self.course_title_label = QLabel("Course Title")
        self.course_title = QLineEdit()

        self.department_label = QLabel("Department")
        self.department = QLineEdit()

        self.section_code_label = QLabel("Section Code")
        self.section_code = QLineEdit()

        self.sy_label = QLabel("Semester / School Year")
        self.sy = QLineEdit()

        self.schedule_label = QLabel("Schedule")
        self.schedule = QLineEdit()

        self.room_label = QLabel("Room")
        self.room = QLineEdit()

        self.addField(self.college_label, 0, 0, 4)
        self.addField(self.college, 1, 0, 4)
        self.addField(self.course_code_label, 3, 0)
        self.addField(self.course_code, 4, 0)
        self.addField(self.faculty_label, 3, 4)
        self.addField(self.faculty, 4, 4)
        self.addField(self.course_title_label, 6, 0)
        self.addField(self.course_title, 7, 0)
        self.addField(self.department_label, 6, 4)
        self.addField(self.department, 7, 4)
        self.addField(self.section_code_label, 9, 0)
        self.addField(self.section_code, 10, 0)
        self.addField(self.sy_label, 9, 4)
        self.addField(self.sy, 10, 4)
        self.addField(self.schedule_label, 12, 0)
        self.addField(self.schedule, 13, 0)
        self.addField(self.room_label, 12, 4)
        self.addField(self.room, 13, 4)

        self.form_layout.setSpacing(3)

        # Set Buttons
        self.buttons_layout.setSpacing(3)

        self.generate_ack = QPushButton("Generate Acknowledgement")
        self.generate_att = QPushButton("Generate Attendance Sheet")

        self.buttons_layout.addWidget(self.generate_att, 0, 0)
        self.buttons_layout.addWidget(self.generate_ack, 0, 2)

        main_layout.addLayout(self.form_layout)
        main_layout.addLayout(self.buttons_layout)

        self.setLayout(main_layout)

    def addField(self, elem, row, col, colspan=2):
        self.form_layout.addWidget(elem, row, col, 1, colspan)
