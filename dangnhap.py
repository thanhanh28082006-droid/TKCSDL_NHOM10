import os
import mysql.connector
from tkinter import *
from tkinter import messagebox


class DangNhapClass:
    def __init__(self, root):
        self.root = root
        self.root.title("Đăng Nhập Hệ Thống")
        self.root.geometry("650x450+600+150")
        self.root.config(bg="white")

        try:
            self.root.focus_force()
            self.root.grab_set()
        except Exception:
            pass

        # Tiêu đề chính
        lbl_tendangnhap = Label(self.root, text="THƯ VIỆN", font=("Times New Roman", 45, "bold"), bg="white",
                                fg="darkgreen")
        lbl_tendangnhap.place(x=150, y=60)

        # Nhãn
        Label(self.root, text="Mã Thủ Thư:", font=("Times New Roman", 17, "bold"), bg="white", fg="black").place(x=30,
                                                                                                                 y=170)
        Label(self.root, text="Mật Khẩu:", font=("Times New Roman", 17, "bold"), bg="white", fg="black").place(x=30,
                                                                                                               y=220)

        # Biến liên kết
        self.var_tendangnhap = StringVar()
        self.var_mk = StringVar()

        # Entry
        self.txt_tendangnhap = Entry(self.root, textvariable=self.var_tendangnhap, font=("Times New Roman", 17, "bold"),
                                     bg="beige")
        self.txt_tendangnhap.place(x=210, y=170, width=390)

        self.txt_mk = Entry(self.root, textvariable=self.var_mk, show="*", font=("Times New Roman", 17, "bold"),
                            bg="beige")
        self.txt_mk.place(x=210, y=220, width=390)

        # Nút Đăng nhập (Đã xóa nút Đăng ký và làm to nút Đăng nhập ra giữa)
        btn_dangnhap = Button(self.root, text="ĐĂNG NHẬP", font=("Times New Roman", 17, "bold"), bg="darkgreen",
                              fg="white", cursor="hand2", command=self.dang_nhap)
        btn_dangnhap.place(x=210, y=290, width=390, height=45)

        self.txt_tendangnhap.focus_set()

    def dang_nhap(self):
        username = self.var_tendangnhap.get().strip()
        password = self.var_mk.get()

        if username == "" or password == "":
            messagebox.showerror("Lỗi", "Vui lòng nhập đầy đủ Mã Thủ Thư và Mật Khẩu!", parent=self.root)
            return

        try:
            # Kết nối vào database ltud chuẩn 3NF
            conn = mysql.connector.connect(host="localhost", user="root", passwd="", database="ltud")
            cur = conn.cursor()

            # Đối chiếu với bảng THU_THU
            sql = "SELECT MatKhau FROM THU_THU WHERE MaThuThu = %s"
            cur.execute(sql, (username,))
            row = cur.fetchone()

            if row is None:
                messagebox.showerror("Lỗi", "Tài khoản không tồn tại!\nVui lòng liên hệ Admin.", parent=self.root)
            elif str(row[0]) != password:
                messagebox.showerror("Lỗi", "Mật khẩu không chính xác!\nVui lòng nhập lại.", parent=self.root)
            else:
                messagebox.showinfo("Thành Công", "Đăng Nhập Thành Công!", parent=self.root)
                self.root.destroy()
                # KHỞI ĐỘNG CHƯƠNG TRÌNH CHÍNH
                os.system("python hethongquanlythuvien.py")

            cur.close()
            conn.close()

        except Exception as ex:
            messagebox.showerror("Lỗi DB", f"Lỗi kết nối cơ sở dữ liệu:\n{ex}", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = DangNhapClass(root)
    root.mainloop()