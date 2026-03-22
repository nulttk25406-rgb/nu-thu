import sys
from PyQt6.QtWidgets import QMainWindow
from nhatky1 import Ui_NhatKyCamXuc

class MainApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_NhatKyCamXuc()
        self.ui.setupUi(self)

        self.connect_signals()
        self.format()

    def connect_signals(self):
        self.ui.btnSave.clicked.connect(self.save_entry)
        self.ui.btn_phantich.clicked.connect(self.analyze_ai)
        self.ui.pB_back.clicked.connect(self.clear_all)
        self.ui.btn_close.clicked.connect(self.close)
        self.ui.btn_minimize.clicked.connect(self.showMinimized)

    def save_entry(self):
        date_str = self.ui.dateEdit.date().toString("dd/MM/yyyy")
        emotion_level = self.ui.progressBar_emotion.value()
        content = self.ui.textE_input.toPlainText()

        if content.strip():
            result = f"Date: {date_str}\nEmotion: {emotion_level}/6\nContent: {content}\n"
            result += "-" * 30 + "\n"
            self.ui.textE_output.append(result)
            self.ui.textE_input.clear()
        else:
            self.ui.textE_output.append("System: Please input content before saving.")

    def analyze_ai(self):
        input_text = self.ui.textE_input.toPlainText()
        if input_text:
            self.ui.textE_output.setText(
                f"AI Insight: Analysis completed for {len(input_text)} characters."
            )
        else:
            self.ui.textE_output.setText("AI Insight: No data available for analysis.")

    def clear_all(self):
        self.ui.textE_input.clear()
        self.ui.textE_output.clear()

    def format(self):
        self.ui.lbl_nhatky.setStyleSheet("font-weight: bold; font-size: 24px; color:#5F7F73;")
        self.resize(1800, 900)
        self.setStyleSheet("""
                QMainWindow {
                    border-image: url(p_Images/background.png) 0 0 0 0 stretch stretch;
                }
            """)
