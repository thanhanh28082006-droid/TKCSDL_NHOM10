from tkinter import *
from tkinter import ttk
import mysql.connector
from tkinter import messagebox


class QuanLyDanhMucClass:
    def __init__(self, root):
        self.root = root
        self.root.title("Quản lý Danh Mục Thư Viện ")
        self.root.geometry("1100x750+200+50")
        self.root.config(bg="beige")

        lbltieude = Label(self.root, text="QUẢN LÝ DANH MỤC & KHO SÁCH", bg="beige", fg="black",
                          bd=10, relief=RIDGE, font=("Times New Roman", 30, "bold"), pady=5)
        lbltieude.pack(side=TOP, fill=X)

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=BOTH, expand=1, padx=20, pady=20)

        # Tab Thủ Thư MỚI THÊM
        self.tab_thuthu = Frame(self.notebook, bg="beige")
        self.notebook.add(self.tab_thuthu, text="🧑‍💼 Quản lý Thủ Thư")

        self.tab_tacgia = Frame(self.notebook, bg="beige")
        self.notebook.add(self.tab_tacgia, text="👥 Quản lý Tác Giả")

        self.tab_nxb = Frame(self.notebook, bg="beige")
        self.notebook.add(self.tab_nxb, text="🏢 Quản lý Nhà Xuất Bản")

        self.tab_sach = Frame(self.notebook, bg="beige")
        self.notebook.add(self.tab_sach, text="📚 Quản lý Kho Sách")

        self.setup_tab_thuthu()
        self.setup_tab_tacgia()
        self.setup_tab_nxb()
        self.setup_tab_sach()

    def connect_db(self):
        try:
            return mysql.connector.connect(host="localhost", user="root", passwd="", database="ltud")
        except Exception as ex:
            messagebox.showerror("Lỗi CSDL", f"Không thể kết nối đến Database.\n{ex}")
            return None

    # ======================================================================================
    # PHẦN 0: TAB QUẢN LÝ THỦ THƯ (TÀI KHOẢN ĐĂNG NHẬP)
    # ======================================================================================
    def setup_tab_thuthu(self):
        self.matt_var = StringVar()
        self.mk_tt_var = StringVar()
        self.ho_tt_var = StringVar()
        self.ten_tt_var = StringVar()
        self.ns_tt_var = StringVar()
        self.sdt_tt_var = StringVar()
        self.cccd_tt_var = StringVar()

        frame_input = LabelFrame(self.tab_thuthu, text="Thông tin Thủ Thư", bg="beige", fg="Green", bd=8, relief=RIDGE,
                                 font=("Times New Roman", 13, "bold"))
        frame_input.place(x=10, y=10, width=400, height=450)

        Label(frame_input, text="Mã thủ thư (Tài khoản):", bg="beige", font=("Times New Roman", 12, "bold")).grid(row=0,
                                                                                                                  column=0,
                                                                                                                  sticky=W,
                                                                                                                  padx=15,
                                                                                                                  pady=12)
        Entry(frame_input, textvariable=self.matt_var, font=("Times New Roman", 12), width=18).grid(row=0, column=1,
                                                                                                    padx=5, pady=12)

        Label(frame_input, text="Mật khẩu:", bg="beige", font=("Times New Roman", 12, "bold")).grid(row=1, column=0,
                                                                                                    sticky=W, padx=15,
                                                                                                    pady=12)
        Entry(frame_input, textvariable=self.mk_tt_var, font=("Times New Roman", 12), width=18).grid(row=1, column=1,
                                                                                                     padx=5, pady=12)

        Label(frame_input, text="Họ:", bg="beige", font=("Times New Roman", 12, "bold")).grid(row=2, column=0, sticky=W,
                                                                                              padx=15, pady=12)
        Entry(frame_input, textvariable=self.ho_tt_var, font=("Times New Roman", 12), width=18).grid(row=2, column=1,
                                                                                                     padx=5, pady=12)

        Label(frame_input, text="Tên:", bg="beige", font=("Times New Roman", 12, "bold")).grid(row=3, column=0,
                                                                                               sticky=W, padx=15,
                                                                                               pady=12)
        Entry(frame_input, textvariable=self.ten_tt_var, font=("Times New Roman", 12), width=18).grid(row=3, column=1,
                                                                                                      padx=5, pady=12)

        Label(frame_input, text="Ngày sinh (YYYY-MM-DD):", bg="beige", font=("Times New Roman", 10, "bold")).grid(row=4,
                                                                                                                  column=0,
                                                                                                                  sticky=W,
                                                                                                                  padx=15,
                                                                                                                  pady=12)
        Entry(frame_input, textvariable=self.ns_tt_var, font=("Times New Roman", 12), width=18).grid(row=4, column=1,
                                                                                                     padx=5, pady=12)

        Label(frame_input, text="Số điện thoại:", bg="beige", font=("Times New Roman", 12, "bold")).grid(row=5,
                                                                                                         column=0,
                                                                                                         sticky=W,
                                                                                                         padx=15,
                                                                                                         pady=12)
        Entry(frame_input, textvariable=self.sdt_tt_var, font=("Times New Roman", 12), width=18).grid(row=5, column=1,
                                                                                                      padx=5, pady=12)

        Label(frame_input, text="Số CCCD:", bg="beige", font=("Times New Roman", 12, "bold")).grid(row=6, column=0,
                                                                                                   sticky=W, padx=15,
                                                                                                   pady=12)
        Entry(frame_input, textvariable=self.cccd_tt_var, font=("Times New Roman", 12), width=18).grid(row=6, column=1,
                                                                                                       padx=5, pady=12)

        frame_btn = Frame(self.tab_thuthu, bd=8, relief=RIDGE, bg="beige")
        frame_btn.place(x=10, y=470, width=400, height=80)

        Button(frame_btn, text="Thêm", command=self.add_thuthu, font=("Times New Roman", 12, "bold"), bg="lightgreen",
               width=7).grid(row=0, column=0, padx=5, pady=15)
        Button(frame_btn, text="Cập nhật", command=self.update_thuthu, font=("Times New Roman", 12, "bold"),
               bg="lightgreen", width=7).grid(row=0, column=1, padx=5, pady=15)
        Button(frame_btn, text="Xóa", command=self.delete_thuthu, font=("Times New Roman", 12, "bold"), bg="lightgreen",
               width=7).grid(row=0, column=2, padx=5, pady=15)
        Button(frame_btn, text="Mới", command=self.clear_thuthu, font=("Times New Roman", 12, "bold"), bg="lightgreen",
               width=7).grid(row=0, column=3, padx=5, pady=15)

        frame_table = Frame(self.tab_thuthu, bd=8, relief=RIDGE, bg="beige")
        frame_table.place(x=430, y=10, width=600, height=540)

        scroll_y = ttk.Scrollbar(frame_table, orient=VERTICAL)
        scroll_x = ttk.Scrollbar(frame_table, orient=HORIZONTAL)
        self.table_tt = ttk.Treeview(frame_table, columns=("matt", "mk", "ho", "ten", "ns", "sdt", "cccd"),
                                     yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)

        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.config(command=self.table_tt.yview)
        scroll_x.config(command=self.table_tt.xview)

        self.table_tt.heading("matt", text="Mã TT (Tài khoản)")
        self.table_tt.heading("mk", text="Mật khẩu")
        self.table_tt.heading("ho", text="Họ")
        self.table_tt.heading("ten", text="Tên")
        self.table_tt.heading("ns", text="Ngày sinh")
        self.table_tt.heading("sdt", text="Số điện thoại")
        self.table_tt.heading("cccd", text="CCCD")
        self.table_tt['show'] = 'headings'

        self.table_tt.column("matt", width=120)
        self.table_tt.column("mk", width=100)
        self.table_tt.column("ho", width=100)
        self.table_tt.column("ten", width=80)
        self.table_tt.column("ns", width=100)
        self.table_tt.column("sdt", width=100)
        self.table_tt.column("cccd", width=120)

        self.table_tt.pack(fill=BOTH, expand=1)
        self.table_tt.bind("<ButtonRelease-1>", self.get_cursor_thuthu)
        self.fetch_thuthu()

    def fetch_thuthu(self):
        conn = self.connect_db()
        if conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM THU_THU")
            rows = cursor.fetchall()
            self.table_tt.delete(*self.table_tt.get_children())
            for row in rows:
                self.table_tt.insert("", END, values=row)
            conn.close()

    def add_thuthu(self):
        if self.matt_var.get() == "" or self.mk_tt_var.get() == "":
            messagebox.showerror("Lỗi", "Mã thủ thư và mật khẩu không được để trống!")
            return
        # RÀNG BUỘC SỐ LIỆU
        if self.sdt_tt_var.get() != "" and not self.sdt_tt_var.get().isdigit():
            messagebox.showerror("Lỗi", "Số điện thoại chỉ được chứa các chữ số!")
            return
        if self.cccd_tt_var.get() != "" and not self.cccd_tt_var.get().isdigit():
            messagebox.showerror("Lỗi", "Số CCCD chỉ được chứa các chữ số!")
            return

        conn = self.connect_db()
        if conn:
            cursor = conn.cursor()
            try:
                ns = self.ns_tt_var.get() if self.ns_tt_var.get() else None
                cursor.execute("INSERT INTO THU_THU VALUES (%s, %s, %s, %s, %s, %s, %s)",
                               (self.matt_var.get(), self.mk_tt_var.get(), self.ho_tt_var.get(),
                                self.ten_tt_var.get(), ns, self.sdt_tt_var.get(), self.cccd_tt_var.get()))
                conn.commit()
                self.fetch_thuthu()
                self.clear_thuthu()
                messagebox.showinfo("Thành công", "Đã thêm tài khoản Thủ thư mới!")
            except Exception as ex:
                messagebox.showerror("Lỗi", f"Có lỗi xảy ra (hoặc trùng mã): {ex}")
            conn.close()

    def update_thuthu(self):
        if self.matt_var.get() == "":
            messagebox.showerror("Lỗi", "Vui lòng chọn thủ thư để cập nhật!")
            return
        # RÀNG BUỘC SỐ LIỆU
        if self.sdt_tt_var.get() != "" and not self.sdt_tt_var.get().isdigit():
            messagebox.showerror("Lỗi", "Số điện thoại chỉ được chứa các chữ số!")
            return
        if self.cccd_tt_var.get() != "" and not self.cccd_tt_var.get().isdigit():
            messagebox.showerror("Lỗi", "Số CCCD chỉ được chứa các chữ số!")
            return

        conn = self.connect_db()
        if conn:
            cursor = conn.cursor()
            try:
                ns = self.ns_tt_var.get() if self.ns_tt_var.get() else None
                cursor.execute(
                    "UPDATE THU_THU SET MatKhau=%s, Ho=%s, Ten=%s, NgaySinh=%s, SDT=%s, CCCD=%s WHERE MaThuThu=%s",
                    (self.mk_tt_var.get(), self.ho_tt_var.get(), self.ten_tt_var.get(),
                     ns, self.sdt_tt_var.get(), self.cccd_tt_var.get(), self.matt_var.get()))
                conn.commit()
                self.fetch_thuthu()
                self.clear_thuthu()
                messagebox.showinfo("Thành công", "Đã cập nhật thông tin Thủ thư!")
            except Exception as ex:
                messagebox.showerror("Lỗi", f"Có lỗi xảy ra: {ex}")
            conn.close()

    def delete_thuthu(self):
        if self.matt_var.get() == "":
            return
        if messagebox.askyesno("Xác nhận", "Xóa tài khoản thủ thư này?"):
            conn = self.connect_db()
            if conn:
                cursor = conn.cursor()
                try:
                    cursor.execute("DELETE FROM THU_THU WHERE MaThuThu=%s", (self.matt_var.get(),))
                    conn.commit()
                    self.fetch_thuthu()
                    self.clear_thuthu()
                    messagebox.showinfo("Thành công", "Đã xóa thủ thư!")
                except Exception as ex:
                    messagebox.showerror("Lỗi", "Không thể xóa do thủ thư này đã duyệt phiếu mượn sách!")
                conn.close()

    def clear_thuthu(self):
        self.matt_var.set("")
        self.mk_tt_var.set("")
        self.ho_tt_var.set("")
        self.ten_tt_var.set("")
        self.ns_tt_var.set("")
        self.sdt_tt_var.set("")
        self.cccd_tt_var.set("")

    def get_cursor_thuthu(self, event=""):
        cursor_row = self.table_tt.focus()
        content = self.table_tt.item(cursor_row)
        row = content["values"]
        if row:
            self.matt_var.set(row[0])
            self.mk_tt_var.set(row[1] if row[1] != 'None' else "")
            self.ho_tt_var.set(row[2] if row[2] != 'None' else "")
            self.ten_tt_var.set(row[3] if row[3] != 'None' else "")
            self.ns_tt_var.set(row[4] if row[4] != 'None' else "")
            self.sdt_tt_var.set(row[5] if row[5] != 'None' else "")
            self.cccd_tt_var.set(row[6] if row[6] != 'None' else "")

    # ======================================================================================
    # PHẦN 1: TAB TÁC GIẢ
    # ======================================================================================
    def setup_tab_tacgia(self):
        self.matacgia_var = StringVar()
        self.ho_tg_var = StringVar()
        self.tendem_tg_var = StringVar()
        self.ten_tg_var = StringVar()
        self.namsinh_tg_var = StringVar()

        frame_input = LabelFrame(self.tab_tacgia, text="Thông tin Tác Giả", bg="beige", fg="Green", bd=8, relief=RIDGE,
                                 font=("Times New Roman", 13, "bold"))
        frame_input.place(x=10, y=10, width=400, height=350)

        Label(frame_input, text="Mã tác giả:", bg="beige", font=("Times New Roman", 12, "bold")).grid(row=0, column=0,
                                                                                                      sticky=W, padx=15,
                                                                                                      pady=15)
        Entry(frame_input, textvariable=self.matacgia_var, font=("Times New Roman", 12), width=20).grid(row=0, column=1,
                                                                                                        padx=10,
                                                                                                        pady=15)

        Label(frame_input, text="Họ:", bg="beige", font=("Times New Roman", 12, "bold")).grid(row=1, column=0, sticky=W,
                                                                                              padx=15, pady=15)
        Entry(frame_input, textvariable=self.ho_tg_var, font=("Times New Roman", 12), width=20).grid(row=1, column=1,
                                                                                                     padx=10, pady=15)

        Label(frame_input, text="Tên đệm:", bg="beige", font=("Times New Roman", 12, "bold")).grid(row=2, column=0,
                                                                                                   sticky=W, padx=15,
                                                                                                   pady=15)
        Entry(frame_input, textvariable=self.tendem_tg_var, font=("Times New Roman", 12), width=20).grid(row=2,
                                                                                                         column=1,
                                                                                                         padx=10,
                                                                                                         pady=15)

        Label(frame_input, text="Tên:", bg="beige", font=("Times New Roman", 12, "bold")).grid(row=3, column=0,
                                                                                               sticky=W, padx=15,
                                                                                               pady=15)
        Entry(frame_input, textvariable=self.ten_tg_var, font=("Times New Roman", 12), width=20).grid(row=3, column=1,
                                                                                                      padx=10, pady=15)

        Label(frame_input, text="Năm sinh:", bg="beige", font=("Times New Roman", 12, "bold")).grid(row=4, column=0,
                                                                                                    sticky=W, padx=15,
                                                                                                    pady=15)
        Entry(frame_input, textvariable=self.namsinh_tg_var, font=("Times New Roman", 12), width=20).grid(row=4,
                                                                                                          column=1,
                                                                                                          padx=10,
                                                                                                          pady=15)

        frame_btn = Frame(self.tab_tacgia, bd=8, relief=RIDGE, bg="beige")
        frame_btn.place(x=10, y=380, width=400, height=80)

        Button(frame_btn, text="Thêm", command=self.add_tacgia, font=("Times New Roman", 12, "bold"), bg="lightgreen",
               width=7).grid(row=0, column=0, padx=5, pady=15)
        Button(frame_btn, text="Cập nhật", command=self.update_tacgia, font=("Times New Roman", 12, "bold"),
               bg="lightgreen", width=7).grid(row=0, column=1, padx=5, pady=15)
        Button(frame_btn, text="Xóa", command=self.delete_tacgia, font=("Times New Roman", 12, "bold"), bg="lightgreen",
               width=7).grid(row=0, column=2, padx=5, pady=15)
        Button(frame_btn, text="Mới", command=self.clear_tacgia, font=("Times New Roman", 12, "bold"), bg="lightgreen",
               width=7).grid(row=0, column=3, padx=5, pady=15)

        frame_table = Frame(self.tab_tacgia, bd=8, relief=RIDGE, bg="beige")
        frame_table.place(x=430, y=10, width=600, height=450)

        scroll_y = ttk.Scrollbar(frame_table, orient=VERTICAL)
        self.table_tg = ttk.Treeview(frame_table, columns=("matg", "ho", "tendem", "ten", "namsinh"),
                                     yscrollcommand=scroll_y.set)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_y.config(command=self.table_tg.yview)

        self.table_tg.heading("matg", text="Mã TG")
        self.table_tg.heading("ho", text="Họ")
        self.table_tg.heading("tendem", text="Tên đệm")
        self.table_tg.heading("ten", text="Tên")
        self.table_tg.heading("namsinh", text="Năm sinh")
        self.table_tg['show'] = 'headings'
        self.table_tg.pack(fill=BOTH, expand=1)
        self.table_tg.bind("<ButtonRelease-1>", self.get_cursor_tacgia)
        self.fetch_tacgia()

    def fetch_tacgia(self):
        conn = self.connect_db()
        if conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM TAC_GIA")
            rows = cursor.fetchall()
            self.table_tg.delete(*self.table_tg.get_children())
            for row in rows:
                self.table_tg.insert("", END, values=row)
            conn.close()

    def add_tacgia(self):
        if self.matacgia_var.get() == "":
            messagebox.showerror("Lỗi", "Mã tác giả không được để trống!")
            return
        # RÀNG BUỘC SỐ LIỆU
        if self.namsinh_tg_var.get() != "" and not self.namsinh_tg_var.get().isdigit():
            messagebox.showerror("Lỗi", "Năm sinh phải là con số nguyên!")
            return

        conn = self.connect_db()
        if conn:
            cursor = conn.cursor()
            try:
                ns = self.namsinh_tg_var.get() if self.namsinh_tg_var.get() else None
                cursor.execute("INSERT INTO TAC_GIA VALUES (%s, %s, %s, %s, %s)",
                               (self.matacgia_var.get(), self.ho_tg_var.get(), self.tendem_tg_var.get(),
                                self.ten_tg_var.get(), ns))
                conn.commit()
                self.fetch_tacgia()
                self.clear_tacgia()
                self.load_combobox_data()
                messagebox.showinfo("Thành công", "Đã thêm tác giả!")
            except Exception as ex:
                messagebox.showerror("Lỗi", f"Có lỗi xảy ra: {ex}")
            conn.close()

    def update_tacgia(self):
        if self.matacgia_var.get() == "":
            messagebox.showerror("Lỗi", "Vui lòng chọn tác giả để cập nhật!")
            return
        # RÀNG BUỘC SỐ LIỆU
        if self.namsinh_tg_var.get() != "" and not self.namsinh_tg_var.get().isdigit():
            messagebox.showerror("Lỗi", "Năm sinh phải là con số nguyên!")
            return

        conn = self.connect_db()
        if conn:
            cursor = conn.cursor()
            try:
                ns = self.namsinh_tg_var.get() if self.namsinh_tg_var.get() else None
                cursor.execute("UPDATE TAC_GIA SET Ho=%s, TenDem=%s, Ten=%s, NamSinh=%s WHERE MaTacGia=%s",
                               (self.ho_tg_var.get(), self.tendem_tg_var.get(), self.ten_tg_var.get(),
                                ns, self.matacgia_var.get()))
                conn.commit()
                self.fetch_tacgia()
                self.clear_tacgia()
                self.load_combobox_data()
                messagebox.showinfo("Thành công", "Đã cập nhật tác giả!")
            except Exception as ex:
                messagebox.showerror("Lỗi", f"Có lỗi xảy ra: {ex}")
            conn.close()

    def delete_tacgia(self):
        if messagebox.askyesno("Xác nhận", "Xóa tác giả này?"):
            conn = self.connect_db()
            if conn:
                cursor = conn.cursor()
                try:
                    cursor.execute("DELETE FROM TAC_GIA WHERE MaTacGia=%s", (self.matacgia_var.get(),))
                    conn.commit()
                    self.fetch_tacgia()
                    self.clear_tacgia()
                    self.load_combobox_data()
                except Exception as ex:
                    messagebox.showerror("Lỗi", "Tác giả này đã có sách, không thể xóa!")
                conn.close()

    def clear_tacgia(self):
        self.matacgia_var.set("")
        self.ho_tg_var.set("")
        self.tendem_tg_var.set("")
        self.ten_tg_var.set("")
        self.namsinh_tg_var.set("")

    def get_cursor_tacgia(self, event=""):
        cursor_row = self.table_tg.focus()
        content = self.table_tg.item(cursor_row)
        row = content["values"]
        if row:
            self.matacgia_var.set(row[0])
            self.ho_tg_var.set(row[1] if row[1] != 'None' else "")
            self.tendem_tg_var.set(row[2] if row[2] != 'None' else "")
            self.ten_tg_var.set(row[3] if row[3] != 'None' else "")
            self.namsinh_tg_var.set(row[4] if row[4] != 'None' else "")

    # ======================================================================================
    # PHẦN 2: TAB NHÀ XUẤT BẢN
    # ======================================================================================
    def setup_tab_nxb(self):
        self.manxb_var = StringVar()
        self.tennxb_var = StringVar()
        self.sdt_nxb_var = StringVar()

        frame_input = LabelFrame(self.tab_nxb, text="Thông tin Nhà Xuất Bản", bg="beige", fg="Green", bd=8,
                                 relief=RIDGE, font=("Times New Roman", 13, "bold"))
        frame_input.place(x=10, y=10, width=400, height=250)

        Label(frame_input, text="Mã NXB:", bg="beige", font=("Times New Roman", 12, "bold")).grid(row=0, column=0,
                                                                                                  sticky=W, padx=15,
                                                                                                  pady=20)
        Entry(frame_input, textvariable=self.manxb_var, font=("Times New Roman", 12), width=20).grid(row=0, column=1,
                                                                                                     padx=10, pady=20)

        Label(frame_input, text="Tên NXB:", bg="beige", font=("Times New Roman", 12, "bold")).grid(row=1, column=0,
                                                                                                   sticky=W, padx=15,
                                                                                                   pady=20)
        Entry(frame_input, textvariable=self.tennxb_var, font=("Times New Roman", 12), width=20).grid(row=1, column=1,
                                                                                                      padx=10, pady=20)

        Label(frame_input, text="Số điện thoại:", bg="beige", font=("Times New Roman", 12, "bold")).grid(row=2,
                                                                                                         column=0,
                                                                                                         sticky=W,
                                                                                                         padx=15,
                                                                                                         pady=20)
        Entry(frame_input, textvariable=self.sdt_nxb_var, font=("Times New Roman", 12), width=20).grid(row=2, column=1,
                                                                                                       padx=10, pady=20)

        frame_btn = Frame(self.tab_nxb, bd=8, relief=RIDGE, bg="beige")
        frame_btn.place(x=10, y=280, width=400, height=80)

        Button(frame_btn, text="Thêm", command=self.add_nxb, font=("Times New Roman", 12, "bold"), bg="lightgreen",
               width=7).grid(row=0, column=0, padx=5, pady=15)
        Button(frame_btn, text="Cập nhật", command=self.update_nxb, font=("Times New Roman", 12, "bold"),
               bg="lightgreen", width=7).grid(row=0, column=1, padx=5, pady=15)
        Button(frame_btn, text="Xóa", command=self.delete_nxb, font=("Times New Roman", 12, "bold"), bg="lightgreen",
               width=7).grid(row=0, column=2, padx=5, pady=15)
        Button(frame_btn, text="Mới", command=self.clear_nxb, font=("Times New Roman", 12, "bold"), bg="lightgreen",
               width=7).grid(row=0, column=3, padx=5, pady=15)

        frame_table = Frame(self.tab_nxb, bd=8, relief=RIDGE, bg="beige")
        frame_table.place(x=430, y=10, width=600, height=450)

        scroll_y = ttk.Scrollbar(frame_table, orient=VERTICAL)
        self.table_nxb = ttk.Treeview(frame_table, columns=("manxb", "tennxb", "sdt"), yscrollcommand=scroll_y.set)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_y.config(command=self.table_nxb.yview)

        self.table_nxb.heading("manxb", text="Mã NXB")
        self.table_nxb.heading("tennxb", text="Tên Nhà Xuất Bản")
        self.table_nxb.heading("sdt", text="Số điện thoại")
        self.table_nxb['show'] = 'headings'

        self.table_nxb.column("manxb", width=100)
        self.table_nxb.column("tennxb", width=250)
        self.table_nxb.column("sdt", width=150)
        self.table_nxb.pack(fill=BOTH, expand=1)
        self.table_nxb.bind("<ButtonRelease-1>", self.get_cursor_nxb)
        self.fetch_nxb()

    def fetch_nxb(self):
        conn = self.connect_db()
        if conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM NHA_XUAT_BAN")
            rows = cursor.fetchall()
            self.table_nxb.delete(*self.table_nxb.get_children())
            for row in rows:
                self.table_nxb.insert("", END, values=row)
            conn.close()

    def add_nxb(self):
        if self.manxb_var.get() == "":
            messagebox.showerror("Lỗi", "Mã NXB không được để trống!")
            return
        # RÀNG BUỘC SỐ LIỆU
        if self.sdt_nxb_var.get() != "" and not self.sdt_nxb_var.get().isdigit():
            messagebox.showerror("Lỗi", "Số điện thoại chỉ được chứa các chữ số!")
            return

        conn = self.connect_db()
        if conn:
            cursor = conn.cursor()
            try:
                cursor.execute("INSERT INTO NHA_XUAT_BAN VALUES (%s, %s, %s)",
                               (self.manxb_var.get(), self.tennxb_var.get(), self.sdt_nxb_var.get()))
                conn.commit()
                self.fetch_nxb()
                self.clear_nxb()
                self.load_combobox_data()
                messagebox.showinfo("Thành công", "Đã thêm NXB!")
            except Exception as ex:
                messagebox.showerror("Lỗi", f"Có lỗi xảy ra: {ex}")
            conn.close()

    def update_nxb(self):
        if self.manxb_var.get() == "":
            messagebox.showerror("Lỗi", "Vui lòng chọn NXB để cập nhật!")
            return
        # RÀNG BUỘC SỐ LIỆU
        if self.sdt_nxb_var.get() != "" and not self.sdt_nxb_var.get().isdigit():
            messagebox.showerror("Lỗi", "Số điện thoại chỉ được chứa các chữ số!")
            return

        conn = self.connect_db()
        if conn:
            cursor = conn.cursor()
            try:
                cursor.execute("UPDATE NHA_XUAT_BAN SET TenNXB=%s, SDT=%s WHERE MaNXB=%s",
                               (self.tennxb_var.get(), self.sdt_nxb_var.get(), self.manxb_var.get()))
                conn.commit()
                self.fetch_nxb()
                self.clear_nxb()
                self.load_combobox_data()
                messagebox.showinfo("Thành công", "Đã cập nhật NXB!")
            except Exception as ex:
                messagebox.showerror("Lỗi", f"Có lỗi xảy ra: {ex}")
            conn.close()

    def delete_nxb(self):
        if messagebox.askyesno("Xác nhận", "Xóa NXB này?"):
            conn = self.connect_db()
            if conn:
                cursor = conn.cursor()
                try:
                    cursor.execute("DELETE FROM NHA_XUAT_BAN WHERE MaNXB=%s", (self.manxb_var.get(),))
                    conn.commit()
                    self.fetch_nxb()
                    self.clear_nxb()
                    self.load_combobox_data()
                except Exception as ex:
                    messagebox.showerror("Lỗi", "NXB này đã có sách, không thể xóa!")
                conn.close()

    def clear_nxb(self):
        self.manxb_var.set("")
        self.tennxb_var.set("")
        self.sdt_nxb_var.set("")

    def get_cursor_nxb(self, event=""):
        cursor_row = self.table_nxb.focus()
        content = self.table_nxb.item(cursor_row)
        row = content["values"]
        if row:
            self.manxb_var.set(row[0])
            self.tennxb_var.set(row[1] if row[1] != 'None' else "")
            self.sdt_nxb_var.set(row[2] if row[2] != 'None' else "")

    # ======================================================================================
    # PHẦN 3: TAB QUẢN LÝ SÁCH (ĐÂY LÀ PHẦN LIÊN KẾT 3NF)
    # ======================================================================================
    def setup_tab_sach(self):
        self.masach_var = StringVar()
        self.tensach_var = StringVar()
        self.namxb_sach_var = StringVar()
        self.nxb_chon_var = StringVar()

        frame_input = LabelFrame(self.tab_sach, text="Tạo Sách Mới", bg="beige", fg="Green", bd=8, relief=RIDGE,
                                 font=("Times New Roman", 13, "bold"))
        frame_input.place(x=10, y=10, width=400, height=350)

        Label(frame_input, text="Mã sách:", bg="beige", font=("Times New Roman", 12, "bold")).grid(row=0, column=0,
                                                                                                   sticky=W, padx=15,
                                                                                                   pady=10)
        Entry(frame_input, textvariable=self.masach_var, font=("Times New Roman", 12), width=20).grid(row=0, column=1,
                                                                                                      padx=10, pady=10)

        Label(frame_input, text="Tên sách:", bg="beige", font=("Times New Roman", 12, "bold")).grid(row=1, column=0,
                                                                                                    sticky=W, padx=15,
                                                                                                    pady=10)
        Entry(frame_input, textvariable=self.tensach_var, font=("Times New Roman", 12), width=20).grid(row=1, column=1,
                                                                                                       padx=10, pady=10)

        Label(frame_input, text="Năm XB:", bg="beige", font=("Times New Roman", 12, "bold")).grid(row=2, column=0,
                                                                                                  sticky=W, padx=15,
                                                                                                  pady=10)
        Entry(frame_input, textvariable=self.namxb_sach_var, font=("Times New Roman", 12), width=20).grid(row=2,
                                                                                                          column=1,
                                                                                                          padx=10,
                                                                                                          pady=10)

        Label(frame_input, text="Nhà Xuất Bản:", bg="beige", font=("Times New Roman", 12, "bold")).grid(row=3, column=0,
                                                                                                        sticky=W,
                                                                                                        padx=15,
                                                                                                        pady=10)
        self.cbo_nxb = ttk.Combobox(frame_input, textvariable=self.nxb_chon_var, font=("Times New Roman", 11), width=21,
                                    state="readonly")
        self.cbo_nxb.grid(row=3, column=1, padx=10, pady=10)

        # ĐÃ XÓA CHỮ "GIỮ CTRL ĐỂ CHỌN NHIỀU"
        Label(frame_input, text="Chọn Tác Giả:", bg="beige", font=("Times New Roman", 12, "bold")).grid(row=4, column=0,
                                                                                                        sticky=NW,
                                                                                                        padx=15,
                                                                                                        pady=10)

        frame_listbox = Frame(frame_input)
        frame_listbox.grid(row=4, column=1, padx=10, pady=10, sticky=W)
        scrollbar_tg = Scrollbar(frame_listbox)
        scrollbar_tg.pack(side=RIGHT, fill=Y)
        self.listbox_tg = Listbox(frame_listbox, font=("Times New Roman", 11), width=22, height=4, selectmode=MULTIPLE,
                                  yscrollcommand=scrollbar_tg.set)
        self.listbox_tg.pack(side=LEFT, fill=BOTH)
        scrollbar_tg.config(command=self.listbox_tg.yview)

        frame_btn = Frame(self.tab_sach, bd=8, relief=RIDGE, bg="beige")
        frame_btn.place(x=10, y=380, width=400, height=80)

        Button(frame_btn, text="Thêm", command=self.add_sach, font=("Times New Roman", 12, "bold"), bg="lightgreen",
               width=7).grid(row=0, column=0, padx=5, pady=15)
        Button(frame_btn, text="Cập nhật", command=self.update_sach, font=("Times New Roman", 12, "bold"),
               bg="lightgreen", width=7).grid(row=0, column=1, padx=5, pady=15)
        Button(frame_btn, text="Xóa", command=self.delete_sach, font=("Times New Roman", 12, "bold"), bg="lightgreen",
               width=7).grid(row=0, column=2, padx=5, pady=15)
        Button(frame_btn, text="Mới", command=self.clear_sach, font=("Times New Roman", 12, "bold"), bg="lightgreen",
               width=7).grid(row=0, column=3, padx=5, pady=15)

        frame_table = Frame(self.tab_sach, bd=8, relief=RIDGE, bg="beige")
        frame_table.place(x=430, y=10, width=600, height=450)

        scroll_y = ttk.Scrollbar(frame_table, orient=VERTICAL)
        scroll_x = ttk.Scrollbar(frame_table, orient=HORIZONTAL)
        self.table_sach = ttk.Treeview(frame_table, columns=("masach", "tensach", "namxb", "nxb", "tacgia"),
                                       yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)

        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.config(command=self.table_sach.yview)
        scroll_x.config(command=self.table_sach.xview)

        self.table_sach.heading("masach", text="Mã Sách")
        self.table_sach.heading("tensach", text="Tên Sách")
        self.table_sach.heading("namxb", text="Năm XB")
        self.table_sach.heading("nxb", text="Nhà Xuất Bản")
        self.table_sach.heading("tacgia", text="Tác Giả (Các tác giả)")
        self.table_sach['show'] = 'headings'

        self.table_sach.column("masach", width=80)
        self.table_sach.column("tensach", width=180)
        self.table_sach.column("namxb", width=70)
        self.table_sach.column("nxb", width=120)
        self.table_sach.column("tacgia", width=200)

        self.table_sach.pack(fill=BOTH, expand=1)
        self.table_sach.bind("<ButtonRelease-1>", self.get_cursor_sach)

        self.load_combobox_data()
        self.fetch_sach()

    def load_combobox_data(self):
        conn = self.connect_db()
        if conn:
            cursor = conn.cursor()
            cursor.execute("SELECT MaNXB, TenNXB FROM NHA_XUAT_BAN")
            nxbs = cursor.fetchall()
            self.cbo_nxb['values'] = [f"{row[0]} - {row[1]}" for row in nxbs]

            self.listbox_tg.delete(0, END)
            cursor.execute("SELECT MaTacGia, Ho, TenDem, Ten FROM TAC_GIA")
            tgs = cursor.fetchall()
            for row in tgs:
                ho = row[1] if row[1] else ""
                dem = row[2] if row[2] else ""
                ten = row[3] if row[3] else ""
                full_name = f"{ho} {dem} {ten}".strip()
                self.listbox_tg.insert(END, f"{row[0]} - {full_name}")
            conn.close()

    def fetch_sach(self):
        conn = self.connect_db()
        if conn:
            cursor = conn.cursor()
            query = """
                SELECT s.MaSoSach, s.TenSach, s.NamXuatBan, n.TenNXB, 
                       GROUP_CONCAT(CONCAT(IFNULL(t.Ho,''), ' ', IFNULL(t.Ten,'')) SEPARATOR ', ') as TacGiaList
                FROM SACH s
                LEFT JOIN NHA_XUAT_BAN n ON s.MaNXB = n.MaNXB
                LEFT JOIN SACH_TAC_GIA st ON s.MaSoSach = st.MaSoSach
                LEFT JOIN TAC_GIA t ON st.MaTacGia = t.MaTacGia
                GROUP BY s.MaSoSach
            """
            cursor.execute(query)
            rows = cursor.fetchall()
            self.table_sach.delete(*self.table_sach.get_children())
            for row in rows:
                self.table_sach.insert("", END, values=row)
            conn.close()

    def add_sach(self):
        if self.masach_var.get() == "" or self.nxb_chon_var.get() == "":
            messagebox.showerror("Lỗi", "Vui lòng nhập mã sách và chọn NXB!")
            return

        # RÀNG BUỘC SỐ LIỆU
        if self.namxb_sach_var.get() != "" and not self.namxb_sach_var.get().isdigit():
            messagebox.showerror("Lỗi", "Năm xuất bản phải là con số nguyên!")
            return

        manxb = self.nxb_chon_var.get().split(" - ")[0]
        selected_indices = self.listbox_tg.curselection()
        if not selected_indices:
            messagebox.showerror("Lỗi", "Vui lòng chọn ít nhất 1 tác giả!")
            return

        conn = self.connect_db()
        if conn:
            cursor = conn.cursor()
            try:
                ns = self.namxb_sach_var.get() if self.namxb_sach_var.get() else None
                cursor.execute("INSERT INTO SACH VALUES (%s, %s, %s, %s)",
                               (self.masach_var.get(), self.tensach_var.get(), ns, manxb))

                for i in selected_indices:
                    matg = self.listbox_tg.get(i).split(" - ")[0]
                    cursor.execute("INSERT INTO SACH_TAC_GIA VALUES (%s, %s)", (self.masach_var.get(), matg))

                conn.commit()
                self.fetch_sach()
                self.clear_sach()
                messagebox.showinfo("Thành công", "Đã thêm sách vào kho!")
            except Exception as ex:
                messagebox.showerror("Lỗi", f"Có lỗi xảy ra: {ex}")
            conn.close()

    def delete_sach(self):
        if self.masach_var.get() == "":
            return
        if messagebox.askyesno("Xác nhận", "Xóa sách này khỏi kho?"):
            conn = self.connect_db()
            if conn:
                cursor = conn.cursor()
                try:
                    cursor.execute("DELETE FROM SACH_TAC_GIA WHERE MaSoSach=%s", (self.masach_var.get(),))
                    cursor.execute("DELETE FROM SACH WHERE MaSoSach=%s", (self.masach_var.get(),))
                    conn.commit()
                    self.fetch_sach()
                    self.clear_sach()
                except Exception as ex:
                    messagebox.showerror("Lỗi", "Sách này đang được mượn, không thể xóa!")
                conn.close()

    def update_sach(self):
        if self.masach_var.get() == "":
            messagebox.showerror("Lỗi", "Vui lòng chọn sách để cập nhật!")
            return

        # RÀNG BUỘC SỐ LIỆU
        if self.namxb_sach_var.get() != "" and not self.namxb_sach_var.get().isdigit():
            messagebox.showerror("Lỗi", "Năm xuất bản phải là con số nguyên!")
            return

        manxb = self.nxb_chon_var.get().split(" - ")[0]
        selected_indices = self.listbox_tg.curselection()

        conn = self.connect_db()
        if conn:
            cursor = conn.cursor()
            try:
                ns = self.namxb_sach_var.get() if self.namxb_sach_var.get() else None
                cursor.execute("UPDATE SACH SET TenSach=%s, NamXuatBan=%s, MaNXB=%s WHERE MaSoSach=%s",
                               (self.tensach_var.get(), ns, manxb, self.masach_var.get()))

                cursor.execute("DELETE FROM SACH_TAC_GIA WHERE MaSoSach=%s", (self.masach_var.get(),))
                for i in selected_indices:
                    matg = self.listbox_tg.get(i).split(" - ")[0]
                    cursor.execute("INSERT INTO SACH_TAC_GIA VALUES (%s, %s)", (self.masach_var.get(), matg))

                conn.commit()
                self.fetch_sach()
                self.clear_sach()
                messagebox.showinfo("Thành công", "Cập nhật sách thành công!")
            except Exception as ex:
                messagebox.showerror("Lỗi", f"Có lỗi xảy ra: {ex}")
            conn.close()

    def clear_sach(self):
        self.masach_var.set("")
        self.tensach_var.set("")
        self.namxb_sach_var.set("")
        self.cbo_nxb.set("")
        self.listbox_tg.selection_clear(0, END)

    def get_cursor_sach(self, event=""):
        cursor_row = self.table_sach.focus()
        content = self.table_sach.item(cursor_row)
        row = content["values"]
        if row:
            self.masach_var.set(row[0])
            self.tensach_var.set(row[1] if row[1] != 'None' else "")
            self.namxb_sach_var.set(row[2] if row[2] != 'None' else "")


if __name__ == '__main__':
    root = Tk()
    obj = QuanLyDanhMucClass(root)
    root.mainloop()
