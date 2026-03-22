import sys
from PyQt6.QtWidgets import QApplication, QDialog
from otpEx import OtpApp

app = QApplication(sys.argv)

dialog = QDialog()
ui = OtpApp()

ui.show()
sys.exit(app.exec())