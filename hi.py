import sys
import random
import smtplib
from email.message import EmailMessage
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox

# Import 2 class từ 2 file .py bạn đã tạo từ Qt Designer
from otp import Ui_otp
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

    # ================= BƯỚC 2: GIAO DIỆN XÁC NHẬN (NỀN XANH LÁ) =================
    def show_step2_verify(self):
        # NẠP GIAO DIỆN MỚI (Lúc này self.ui cũ biến mất)
        self.ui = Ui_Verify()
        self.ui.setupUi(self)
        self.setWindowTitle("Bước 2: Xác nhận OTP")

        # Cố định kích thước cửa sổ cho khớp với file xacnhan.ui của bạn
        self.setFixedSize(649, 352)

        # Kết nối nút xác nhận của màn hình xanh lá
        self.ui.pB_xacnhan.clicked.connect(self.handle_verify_logic)
        self.ui.lbl_er.setText("")  # Xóa thông báo lỗi

    # ================= LOGIC XỬ LÝ =================
    def handle_send_otp(self):
        # LẤY EMAIL TRƯỚC KHI CHUYỂN MÀN HÌNH (Rất quan trọng)
        self.target_email = self.ui.lineE_email.text().strip()

        if "@" not in self.target_email:
            QMessageBox.warning(self, "Lỗi", "Email không hợp lệ!")
            return

        self.generated_otp = str(random.randint(100000, 999999))

        # Gửi mail thực tế
        if self.send_mail(self.target_email, self.generated_otp):
            QMessageBox.information(self, "Thành công", "Đã gửi mã!")

            # GỬI XONG MỚI CHUYỂN SANG GIAO DIỆN XÁC NHẬN.UI
            self.show_step2_verify()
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

    def handle_verify_code(self):
        # Lúc này self.ui đã là của xacnhan.py nên gọi được LineE_nhapma
        user_code = self.ui.LineE_nhapma.text().strip()

        if user_code == self.generated_otp:
            QMessageBox.information(self, "Thành công", "Mã xác nhận chính xác!")
            self.close()
        else:
            # Hiện thông báo lỗi đỏ trực tiếp lên label lbl_er
            self.ui.lbl_er.setText("Mã OTP không đúng!")
            self.ui.lbl_er.setStyleSheet("color: red; font-weight: bold;")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ForgotPasswordController()
    window.show()
    sys.exit(app.exec())