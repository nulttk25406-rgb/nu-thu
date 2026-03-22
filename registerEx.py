import os
import json

from PyQt6.QtWidgets import QMainWindow, QLineEdit, QMessageBox
from PyQt6.QtCore import QSize, Qt
from PyQt6.QtGui import QIcon, QPixmap

from register import Ui_Register


class RegisterEx(QMainWindow, Ui_Register):

    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.format()
        self.default_value()

        # window buttons
        self.btn_minimize.clicked.connect(self.minimize_window)
        self.btn_maximize.clicked.connect(self.maximize_window)
        self.btn_close.clicked.connect(self.close_window)

        # events
        self.binding_events()

        # load background safely
        base_dir = os.path.dirname(__file__)
        img_path = os.path.join(base_dir, "p_Images", "background.png")

        pix = QPixmap(img_path)
        self.label_background.setPixmap(pix)
        self.label_background.setScaledContents(True)

    # ================= UI =================
    def format(self):
        self.label_dangky.setStyleSheet("color:#5F7F73;font-weight:700;")

        self.lbl_error.setStyleSheet("color:red;")
        self.lbl_error.setVisible(False)
        self.lbl_error.setWordWrap(True)
        self.lbl_error.setMinimumHeight(50)

    def default_value(self):
        self.LineE_hovaten.setPlaceholderText("Nhập họ và tên")
        self.LineE_tendangnhap.setPlaceholderText("Nhập tên đăng nhập")
        self.LineE_email.setPlaceholderText("Nhập email")  # ✅ thêm
        self.LineE_matkhau.setPlaceholderText("Nhập mật khẩu")
        self.LineE_xacnhan.setPlaceholderText("Xác nhận mật khẩu")

        self.LineE_matkhau.setEchoMode(QLineEdit.EchoMode.Password)
        self.LineE_xacnhan.setEchoMode(QLineEdit.EchoMode.Password)

    # ================= Window =================
    def minimize_window(self):
        self.showMinimized()

    def maximize_window(self):
        if self.isMaximized():
            self.showNormal()
        else:
            self.showMaximized()

    def close_window(self):
        msg = QMessageBox()
        msg.setText("Bạn có chắc chắn muốn thoát ứng dụng không?")
        msg.setWindowTitle("Xác nhận thoát")
        msg.setIcon(QMessageBox.Icon.Question)
        msg.setStandardButtons(QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)

        if msg.exec() == QMessageBox.StandardButton.Yes:
            self.close()

    # ================= Events =================
    def binding_events(self):
        self.btn_eye_password.clicked.connect(self.toggle_password)
        self.btn_eye_confirm.clicked.connect(self.toggle_confirm)

        self.LineE_hovaten.textChanged.connect(self.hide_error)
        self.LineE_tendangnhap.textChanged.connect(self.hide_error)
        self.LineE_email.textChanged.connect(self.hide_error)
        self.LineE_matkhau.textChanged.connect(self.hide_error)
        self.LineE_xacnhan.textChanged.connect(self.hide_error)

        self.pB_dangky.clicked.connect(self.register)
        self.pB_dangnhap.clicked.connect(self.back_login)

        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)

    # ================= Password =================
    def toggle_password(self):
        if self.LineE_matkhau.echoMode() == QLineEdit.EchoMode.Password:
            self.LineE_matkhau.setEchoMode(QLineEdit.EchoMode.Normal)
            self.btn_eye_password.setIcon(QIcon("p_Images/eye_open.jpeg"))
            self.btn_eye_password.setIconSize(QSize(28, 28))
        else:
            self.LineE_matkhau.setEchoMode(QLineEdit.EchoMode.Password)
            self.btn_eye_password.setIcon(QIcon("p_Images/eye_close.png"))
            self.btn_eye_password.setIconSize(QSize(20, 20))

    def toggle_confirm(self):
        if self.LineE_xacnhan.echoMode() == QLineEdit.EchoMode.Password:
            self.LineE_xacnhan.setEchoMode(QLineEdit.EchoMode.Normal)
            self.btn_eye_confirm.setIcon(QIcon("p_Images/eye_open.jpeg"))
            self.btn_eye_confirm.setIconSize(QSize(28, 28))
        else:
            self.LineE_xacnhan.setEchoMode(QLineEdit.EchoMode.Password)
            self.btn_eye_confirm.setIcon(QIcon("p_Images/eye_close.png"))
            self.btn_eye_confirm.setIconSize(QSize(20, 20))

    # ================= Error =================
    def show_error(self, message):
        self.lbl_error.setText(message)
        self.lbl_error.setVisible(True)

    def hide_error(self):
        self.lbl_error.setText("")
        self.lbl_error.setVisible(False)

    # ================= Validate Email =================
    def is_valid_email(self, email):
        return "@" in email and "." in email

    # ================= Register Logic =================
    def register(self):
        fullname = self.LineE_hovaten.text().strip()
        username = self.LineE_tendangnhap.text().strip()
        email = self.LineE_email.text().strip()  # ✅ lấy email
        password = self.LineE_matkhau.text()
        confirm = self.LineE_xacnhan.text()

        # validate empty
        if not fullname or not username or not email or not password or not confirm:
            self.show_error("Vui lòng nhập đầy đủ thông tin")
            return

        # validate email
        if not self.is_valid_email(email):
            self.show_error("Email không hợp lệ")
            return

        if password != confirm:
            self.show_error("Mật khẩu xác nhận không khớp")
            return

        if len(username) < 4 or len(username) > 20:
            self.show_error("Tên đăng nhập phải từ 4-20 ký tự")
            return

        if " " in username:
            self.show_error("Tên đăng nhập không được có khoảng trắng")
            return

        if len(password) < 6 or len(password) > 20:
            self.show_error("Mật khẩu phải từ 6-20 ký tự")
            return

        has_letter = any(c.isalpha() for c in password)
        has_number = any(c.isdigit() for c in password)

        if not (has_letter and has_number):
            self.show_error("Mật khẩu phải có chữ và số")
            return

        self.hide_error()

        # save data
        os.makedirs("Data", exist_ok=True)
        filename = "Data/accounts.json"

        try:
            with open(filename, "r", encoding="utf8") as f:
                data = json.load(f)
        except FileNotFoundError:
            data = {"users": []}

        # check duplicate username/email
        for user in data["users"]:
            if username == user["username"]:
                self.show_error("Tên đăng nhập đã tồn tại")
                return
            if email == user.get("email"):
                self.show_error("Email đã được sử dụng")
                return

        new_user = {
            "fullname": fullname,
            "username": username,
            "email": email,  # ✅ thêm email
            "password": password
        }

        data["users"].append(new_user)

        with open(filename, "w", encoding="utf8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

        print("Đăng ký thành công")

        # chuyển sang login
        from loginEx import LoginEx
        self.login = LoginEx()
        self.login.show()
        self.close()

    # ================= Navigation =================
    def back_login(self):
        from loginEx import LoginEx

        self.login = LoginEx()
        self.login.show()
        self.close()







