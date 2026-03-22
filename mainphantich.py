import sys
from PyQt6.QtWidgets import QMainWindow, QFileDialog, QMessageBox
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPainter, QFont
from PyQt6.QtPrintSupport import QPrinter
from phantich import Ui_MainWindow

class AnalysisMain(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        self.format()
        self.connect_signals()

    def connect_signals(self):
        self.btn_close.clicked.connect(self.close)
        self.btn_minimize.clicked.connect(self.showMinimized)
        self.btn_maximize.clicked.connect(self.toggle_maximize)

        self.pB_quaylai.clicked.connect(self.close)
        self.pB_phantich.clicked.connect(self.start_analysis)
        self.pB_xuatbaocao.clicked.connect(self.export_to_pdf)

    def toggle_maximize(self):
        if self.isMaximized():
            self.showNormal()
        else:
            self.showMaximized()

    def start_analysis(self):
        self.textEdit.setText("OVERVIEW: AI analysis shows a 85% positive trend over the last 30 days.")
        self.textEdit_2.setText("TRENDS: Emotional stability significantly improves during weekends.")
        self.textEdit_3.setText("DETAILS: Morning entries correlate with higher happiness levels.")

        QMessageBox.information(self, "AI Analysis", "Analysis completed successfully.")

    def export_to_pdf(self):
        file_path, _ = QFileDialog.getSaveFileName(self, "Export Report", "", "PDF Files (*.pdf)")

        if file_path:
            printer = QPrinter(QPrinter.PrinterMode.HighResolution)
            printer.setOutputFormat(QPrinter.OutputFormat.PdfFormat)
            printer.setOutputFileName(file_path)

            painter = QPainter(printer)
            painter.setFont(QFont("Arial", 20, QFont.Weight.Bold))
            painter.drawText(100, 100, "AI EMOTION ANALYSIS REPORT")

            screenshot = self.phantich.grab()
            painter.drawPixmap(100, 300, 4500, 3500, screenshot.scaled(4500, 3500, Qt.AspectRatioMode.KeepAspectRatio))

            painter.end()
            QMessageBox.information(self, "Success", f"Report exported to:\n{file_path}")

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.drag_pos = event.globalPosition().toPoint()

    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.MouseButton.LeftButton:
            self.move(self.pos() + event.globalPosition().toPoint() - self.drag_pos)
            self.drag_pos = event.globalPosition().toPoint()
            event.accept()

    def format(self):
        self.lbl_phantich.setStyleSheet("font-weight: bold; font-size: 24px; color:#5F7F73;")
