import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton,
    QFileDialog, QLineEdit, QLabel, QMessageBox, QHBoxLayout, QStackedWidget
)
# import pandas as pd
# from docxtpl import DocxTemplate
from components.LeftNav import LeftNav
from generators.acknowledgement import AcknowledgementUI

class DocumentGenerator(QWidget):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Acknowledgement Sheet Generator")
        self.resize(800, 400)

        layout = QHBoxLayout()

        self.nav = LeftNav()
        self.stack = QStackedWidget()

        self.stack.addWidget(AcknowledgementUI())
        self.stack.addWidget(QLabel("Research Paper Page"))
        self.stack.addWidget(QLabel("Communication Letter Page"))

        layout.addWidget(self.nav)
        layout.addWidget(self.stack)

        self.setLayout(layout)

        # Connect switch_index signal to switch_page method
        self.nav.switch_index.connect(self.switch_page)

    def switch_page(self, index):
        self.stack.setCurrentIndex(index)

    #     self.layout = QVBoxLayout()
    #
    #     # Input fields
    #     self.college_input = QLineEdit()
    #     self.subject_input = QLineEdit()
    #     self.faculty_input = QLineEdit()
    #     self.title_input = QLineEdit()
    #     self.department_input = QLineEdit()
    #     self.section_input = QLineEdit()
    #     self.sy_input = QLineEdit()
    #     self.schedule_input = QLineEdit()
    #     self.room_input = QLineEdit()
    #
    #     self.load_btn = QPushButton("Load Student CSV")
    #     self.generate_btn = QPushButton("Generate Document")
    #
    #     # Setup UI
    #     self.layout.addWidget(QLabel("College:"))
    #     self.layout.addWidget(self.college_input)
    #     self.layout.addWidget(QLabel("Subject Course No.:"))
    #     self.layout.addWidget(self.subject_input)
    #     self.layout.addWidget(QLabel("Faculty:"))
    #     self.layout.addWidget(self.faculty_input)
    #     self.layout.addWidget(QLabel("Subject Descriptive Title:"))
    #     self.layout.addWidget(self.title_input)
    #     self.layout.addWidget(QLabel("Department"))
    #     self.layout.addWidget(self.department_input)
    #     self.layout.addWidget(QLabel("Section Code:"))
    #     self.layout.addWidget(self.section_input)
    #     self.layout.addWidget(QLabel("Semester/School Year:"))
    #     self.layout.addWidget(self.sy_input)
    #     self.layout.addWidget(QLabel("Schedule:"))
    #     self.layout.addWidget(self.schedule_input)
    #     self.layout.addWidget(QLabel("Room:"))
    #     self.layout.addWidget(self.room_input)
    #
    #
    #     self.layout.addWidget(self.load_btn)
    #     self.layout.addWidget(self.generate_btn)
    #
    #     self.setLayout(self.layout)
    #
    #     # Connections
    #     self.load_btn.clicked.connect(self.load_csv)
    #     self.generate_btn.clicked.connect(self.generate_doc)
    #
    #     self.students_df = None
    #
    # def load_csv(self):
    #     try:
    #         path, _ = QFileDialog.getOpenFileName(self, "Open CSV", "", "CSV Files (*.csv)")
    #         if path:
    #             self.students_df = pd.read_csv(path, encoding="cp1252")
    #             QMessageBox.information(self, "Loaded", f"{len(self.students_df)} students loaded.")
    #     except Exception as e:
    #         QMessageBox.critical(self, 'Error', str(e))
    #
    # def generate_doc(self):
    #     if self.students_df is None:
    #         QMessageBox.warning(self, "No CSV", "Please load a student CSV first.")
    #         return
    #
    #     tpl = DocxTemplate("../Acknowledgement.docx")
    #
    #     context = {
    #         "College": self.college_input.text(),
    #         "Faculty": self.faculty_input.text(),
    #         "SubjectCourse": self.subject_input.text(),
    #         "SubjectTitle": self.title_input.text(),
    #         "Department": self.department_input.text(),
    #         "SectionCode": self.section_input.text(),
    #         "SY": self.sy_input.text(),
    #         "Schedule": self.schedule_input.text(),
    #         "Room": self.room_input.text(),
    #         "students": self.students_df.to_dict(orient="records")
    #     }
    #
    #     # print(context.students)
    #
    #     try:
    #         tpl.render(context)
    #         tpl.save("output.docx")
    #         QMessageBox.information(self, "Success", "Document generated as output.docx")
    #     except Exception as e:
    #         QMessageBox.critical(self, 'Error', str(e))


# Run app
app = QApplication(sys.argv)
window = DocumentGenerator()
window.show()
sys.exit(app.exec())