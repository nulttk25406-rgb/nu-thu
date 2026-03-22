from PyQt6.QtWidgets import QMainWindow, QVBoxLayout, QTextEdit, QFileDialog, QMessageBox
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPainter, QPixmap, QFont
from PyQt6.QtPrintSupport import QPrinter

from bieudo1 import Ui_MainWindow
from bieu_do import BieuDoProcessor

class ChartLogic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        self.processor = BieuDoProcessor(self.widget)
        self.init_stats_display()
        self.format_ui()
        self.connect_signals()
        self.update_view("7 ngày")

    def init_stats_display(self):
        if not self.widget_2.layout():
            layout = QVBoxLayout(self.widget_2)
            self.widget_2.setLayout(layout)

        self.text_display = QTextEdit()
        self.text_display.setReadOnly(True)
        self.text_display.setStyleSheet("border: none; background: transparent; font-size: 15px;")
        self.widget_2.layout().addWidget(self.text_display)

    def format_ui(self):
        self.btn_close.setText("×")
        self.btn_maximize.setText("□")
        self.btn_minimize.setText("–")

        self.centralwidget.setStyleSheet("""
            #centralwidget {
                background-color: white; 
                border-radius: 20px; 
                border: 1px solid #CCCCCC;
            }
        """)
        self.label_bieudo.setStyleSheet("font-weight: bold; font-size: 24px; color:#5F7F73;")
        self.resize(1800, 900)
        self.setStyleSheet("""
                        QMainWindow {
                            border-image: url(p_Images/background.png) 0 0 0 0 stretch stretch;
                        }
                    """)

    def connect_signals(self):
        self.btn_close.clicked.connect(self.close)
        self.btn_maximize.clicked.connect(self.toggle_maximize)
        self.btn_minimize.clicked.connect(self.showMinimized)
        self.comboBox.currentTextChanged.connect(self.update_view)
        self.btnBack.clicked.connect(self.close)
        self.btnExport.clicked.connect(self.export_to_pdf)

    def toggle_maximize(self):
        if self.isMaximized():
            self.showNormal()
        else:
            self.showMaximized()

    def update_view(self, time_range):
        data = self.processor.get_statistics(time_range)

        html_content = f"""
            <h2>THONG KE {time_range.upper()}</h2>
            <p><b>Ngay tích cuc nhat:</b> {data['vui']}</p>
            <p><b>Ngay tram lang nhat:</b> {data['buon']}</p>
            <p><b>Tong so ghi chep:</b> {data['tong']}</p>
        """
        self.text_display.setHtml(html_content)
        self.processor.create_chart(time_range)

    def export_to_pdf(self):
        path, _ = QFileDialog.getSaveFileName(self, "Export PDF", "Report.pdf", "PDF Files (*.pdf)")
        if not path:
            return

        printer = QPrinter(QPrinter.PrinterMode.HighResolution)
        printer.setOutputFormat(QPrinter.OutputFormat.PdfFormat)
        printer.setOutputFileName(path)

        painter = QPainter(printer)

        logo = QPixmap("../../p_Images/logo.png")
        if not logo.isNull():
            painter.drawPixmap(100, 100, 600, 600, logo)

        painter.setFont(QFont("Arial", 22, QFont.Weight.Bold))
        painter.drawText(800, 450, "ANALYSIS REPORT")

        painter.setFont(QFont("Arial", 12))
        raw_text = self.text_display.toPlainText()
        painter.drawText(100, 1200, raw_text)

        chart_image = self.widget.grab()
        painter.drawPixmap(100, 2700, 4000, 3000,
                           chart_image.scaled(4000, 3000, Qt.AspectRatioMode.KeepAspectRatio))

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


