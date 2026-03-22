import sys
import random
import smtplib
from email.message import EmailMessage
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox

# Import 2 class từ 2 file .py bạn đã tạo từ Qt Designer
from otp import Ui_otp
from xacnhanEx import VerifyEx
from xacnhan import Ui_Dialog as Ui_Verify


class ForgotPasswordController(QMainWindow):
    def __init__(self):
        super().__init__()

        # Cấu hình mail
        self.sender_email = "minhthu2647@gmail.com"
        self.app_password = "eqrvveoozvpdtmvk"
        self.generated_otp = None
        self.target_email = ""

        # MẶC ĐỊNH: Hiện màn hình 1 (Nhập Email)
        self.show_step1_email()

    # ================= BƯỚC 1: GIAO DIỆN NHẬP EMAIL =================
    def show_step1_email(self):
        self.ui = Ui_otp()
        self.ui.setupUi(self)
        self.setWindowTitle("Bước 1: Nhập Email")

        # Kết nối nút gửi mã
        self.ui.pB_otp.clicked.connect(self.handle_send_otp)



    # ================= LOGIC XỬ LÝ =================
    def handle_send_otp(self):
        self.target_email = self.ui.lineE_email.text().strip()

        if "@" not in self.target_email:
            QMessageBox.warning(self, "Lỗi", "Email không hợp lệ!")
            return

        self.generated_otp = str(random.randint(100000, 999999))

        if self.send_mail(self.target_email, self.generated_otp):
            QMessageBox.information(self, "Thành công", "Đã gửi mã!")

            # 👉 MỞ MÀN VERIFY
            self.verify_window = VerifyEx(self.generated_otp)
            self.verify_window.show()

            # 👉 đóng màn email (tuỳ bạn)
            self.close()

        else:
            QMessageBox.critical(self, "Lỗi", "Không gửi được mail!")

    def send_mail(self, receiver, otp):
        try:
            msg = EmailMessage()
            msg.set_content(f"Mã OTP là: {otp}")
            msg['Subject'] = "XÁC NHẬN OTP"
            msg['From'] = self.sender_email
            msg['To'] = receiver
            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login(self.sender_email, self.app_password)
                smtp.send_message(msg)
            return True
        except:
            return False



if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ForgotPasswordController()
    window.show()
    sys.exit(app.exec())