import sys
from PyQt6.QtWidgets import QMainWindow, QFileDialog, QMessageBox
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPainter, QFont
from PyQt6.QtPrintSupport import QPrinter
from lich1 import Ui_MainWindow

class CalendarMain(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        self.init_combobox_data()
        self.connect_events()

    def init_combobox_data(self):
        months = [f"Tháng {i}" for i in range(1, 13)]
        self.comboBox.addItems(months)

        years = [str(i) for i in range(2020, 2031)]
        self.comboBox_2.addItems(years)

        from datetime import datetime
        now = datetime.now()
        self.comboBox.setCurrentIndex(now.month - 1)
        self.comboBox_2.setCurrentText(str(now.year))

    def connect_events(self):
        self.btn_close.clicked.connect(self.close)
        self.btn_minimize.clicked.connect(self.showMinimized)
        self.btn_maximize.clicked.connect(self.toggle_maximize)

        self.pushButton.clicked.connect(self.export_pdf)
        self.pushButton_2.clicked.connect(self.close)

        self.comboBox.currentIndexChanged.connect(self.update_calendar)
        self.comboBox_2.currentIndexChanged.connect(self.update_calendar)

    def toggle_maximize(self):
        if self.isMaximized():
            self.showNormal()
        else:
            self.showMaximized()

    def update_calendar(self):
        month = self.comboBox.currentIndex() + 1
        year = int(self.comboBox_2.currentText())
        from PyQt6.QtCore import QDate
        self.calendarWidget.setSelectedDate(QDate(year, month, 1))

    def export_pdf(self):
        path, _ = QFileDialog.getSaveFileName(self, "Save PDF", "", "PDF Files (*.pdf)")

        if path:
            printer = QPrinter(QPrinter.PrinterMode.HighResolution)
            printer.setOutputFormat(QPrinter.OutputFormat.PdfFormat)
            printer.setOutputFileName(path)

            painter = QPainter(printer)
            painter.setFont(QFont("Arial", 20, QFont.Weight.Bold))
            painter.drawText(100, 100, f"REPORT - {self.comboBox.currentText()} / {self.comboBox_2.currentText()}")

            screen_shot = self.layoutWidget.grab()
            painter.drawPixmap(100, 300, 4500, 3500, screen_shot.scaled(4500, 3500, Qt.AspectRatioMode.KeepAspectRatio))

            painter.end()
            QMessageBox.information(self, "Success", "Exported successfully")

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.drag_pos = event.globalPosition().toPoint()

    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.MouseButton.LeftButton:
            self.move(self.pos() + event.globalPosition().toPoint() - self.drag_pos)
            self.drag_pos = event.globalPosition().toPoint()
            event.accept()