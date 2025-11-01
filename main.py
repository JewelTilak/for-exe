import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QGridLayout, QPushButton, QMessageBox, QInputDialog
)
from PyQt5.QtGui import QIcon
import subprocess


class FaceApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Face Recognition System")
        self.setGeometry(100, 50, 100, 200)
        # self.showFullScreen()

        layout = QGridLayout()
        layout.setSpacing(20)

        # Buttons
        self.register_btn = QPushButton("Register\nNew Face")
        self.recognize_btn = QPushButton("Recognize\nFace")
        self.manage_btn = QPushButton("Manage\nDataset")
        self.quit_btn = QPushButton("Exit")

        # Make buttons square and stylish
        for btn in [self.register_btn, self.recognize_btn, self.manage_btn, self.quit_btn]:
            btn.setFixedSize(580, 300)
            btn.setStyleSheet("""
                QPushButton {
                    font-size: 14px;
                    border-radius: 15px;
                    background-color: #0078d7;
                    color: white;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #005a9e;
                }
                QPushButton:pressed {
                    background-color: #003f73;
                }
            """)

        # Arrange buttons in 2x2 grid
        layout.addWidget(self.register_btn, 0, 0)
        layout.addWidget(self.recognize_btn, 0, 1)
        layout.addWidget(self.manage_btn, 1, 0)
        layout.addWidget(self.quit_btn, 1, 1)

        # Connect actions
        self.register_btn.clicked.connect(self.register_face)
        self.recognize_btn.clicked.connect(self.recognize_face)
        self.manage_btn.clicked.connect(self.manage_dataset)
        self.quit_btn.clicked.connect(self.close)

        self.setLayout(layout)

    def register_face(self):
        name, ok = QInputDialog.getText(self, "Register New Face", "Enter the name of the person:")
        if ok and name.strip():
            base_dir = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
            train_exe = os.path.join(base_dir, "train.exe")

            if not os.path.exists(train_exe):
                QMessageBox.warning(self, "Error", "train.exe not found! Please ensure it is in the same folder.")
                return

            subprocess.Popen([train_exe, name.strip()], shell=True, close_fds=True)
        else:
            QMessageBox.information(self, "Cancelled", "Registration cancelled.")


    def recognize_face(self):
        base_dir = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
        recognise_exe = os.path.join(base_dir, "recognise.exe")

        if not os.path.exists(recognise_exe):
            QMessageBox.warning(self, "Error", "recognise.exe not found! Please ensure it is in the same folder.")
            return

        subprocess.Popen([recognise_exe], shell=True, close_fds=True)





    def manage_dataset(self):
        folder = "data"
        if not os.path.exists(folder):
            os.makedirs(folder)
        files = [f for f in os.listdir(folder) if f.endswith('.npy')]

        if not files:
            QMessageBox.information(self, "No Data", "No registered faces found.")
            return

        file, ok = QInputDialog.getItem(self, "Manage Dataset", "Choose file:", files, 0, False)
        if ok and file:
            choice, ok2 = QInputDialog.getItem(self, "Action", "Choose an action:", ["Rename", "Delete"], 0, False)
            if ok2:
                if choice == "Rename":
                    new_name, ok3 = QInputDialog.getText(self, "Rename", "Enter new name:")
                    if ok3 and new_name:
                        os.rename(os.path.join(folder, file), os.path.join(folder, new_name + ".npy"))
                        QMessageBox.information(self, "Renamed", f"{file} → {new_name}.npy")
                elif choice == "Delete":
                    confirm = QMessageBox.question(self, "Confirm", f"Delete {file}?", QMessageBox.Yes | QMessageBox.No)
                    if confirm == QMessageBox.Yes:
                        os.remove(os.path.join(folder, file))
                        QMessageBox.information(self, "Deleted", f"{file} deleted.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = FaceApp()
    window.show()
    sys.exit(app.exec_())
