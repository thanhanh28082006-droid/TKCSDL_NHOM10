from tkinter import *
from tkinter import ttk
import mysql.connector
from tkinter import messagebox
import tkinter
import datetime
import re


class HeThongQuanLyThuVienClass:
    def __init__(self, root):
        self.root = root
        self.root.title("Hệ thống quản lý thư viện")
        self.root.geometry("1600x1200+0+0")

        # =========================================================
        # TỪ ĐIỂN CẤU HÌNH THAM SỐ HỆ THỐNG (CHUẨN NGHIỆP VỤ)
        # =========================================================
        self.MAX_NGAY_MUON = 15  # Mặc định cho mượn 15 ngày
        self.PHI_PHAT_NGAY = 5000  # Phạt 5.000đ cho mỗi ngày trễ
        self.MAX_SACH_MUON = 3  # Mỗi người chỉ được mượn tối đa 3 cuốn cùng lúc

        # Biến số
        self.mamuon_var = StringVar()
        self.chucvu_var = StringVar()
        self.mstv_var = StringVar()
        self.mssv_var = StringVar()
        self.ho_var = StringVar()
        self.ten_var = StringVar()
        self.sonha_var = StringVar()
        self.tenduong_var = StringVar()
        self.thanhpho_var = StringVar()
        self.sdt_var = StringVar()
        self.mssach_var = StringVar()
        self.tensach_var = StringVar()
        self.tacgia_var = StringVar()
        self.namxb_var = StringVar()
        self.nhaxb_var = StringVar()
        self.ngaymuonsach_var = StringVar()
        self.ngaytrasach_var = StringVar()
        self.songaymuon_var = StringVar()
        self.phitramuon_var = StringVar()
        self.ngayhethan_var = StringVar()
        self.phimuon_var = StringVar()
        self.trangthai_var = StringVar()

        self.db_books_data = {}

        lbltieude = Label(self.root, text="HỆ THỐNG QUẢN LÝ THƯ VIỆN (UTH)", bg="beige", fg="black",
                          bd=20, relief=RIDGE, font=("Times New Roman", 50, "bold"), padx=2, pady=6)
        lbltieude.pack(side=TOP, fill=X)

        frame = Frame(self.root, bd=12, relief=RIDGE, padx=20, bg="beige")
        frame.place(x=0, y=130, width=1560, height=450)

        DataFrameLeft = LabelFrame(frame, text="Thông tin mượn sách", bg="beige", fg="Green",
                                   bd=12, relief=RIDGE, font=("Times New Roman", 15, "bold"))
        DataFrameLeft.place(x=0, y=5, width=1020, height=410)

        for i in (0, 2, 4):
            DataFrameLeft.grid_columnconfigure(i, weight=0)
        for i in (1, 3, 5):
            DataFrameLeft.grid_columnconfigure(i, weight=1)

        # =========================================================================
        # CỘT 1: THÔNG TIN NGƯỜI MƯỢN SÁCH
        # =========================================================================
        lblChucvu = Label(DataFrameLeft, bg="beige", text="Chức vụ", font=("Times New Roman", 12, "bold"))
        lblChucvu.grid(row=0, column=0, sticky=W, padx=10, pady=5)
        comChucvu = ttk.Combobox(DataFrameLeft, font=("Times New Roman", 12, "bold"), textvariable=self.chucvu_var,
                                 width=20, state="readonly")
        comChucvu["values"] = ("Sinh viên", "Giảng viên")
        comChucvu.current(0)
        comChucvu.grid(row=0, column=1, padx=10, pady=5)

        lblMSTV = Label(DataFrameLeft, bg="beige", text="Mã thư viện", font=("Times New Roman", 12, "bold"))
        lblMSTV.grid(row=1, column=0, sticky=W, padx=10, pady=5)
        txtMSTV = Entry(DataFrameLeft, font=("Times New Roman", 12, "bold"), textvariable=self.mstv_var, width=20,
                        state="readonly", fg="blue")
        txtMSTV.grid(row=1, column=1, padx=10, pady=5)

        lblMSSV = Label(DataFrameLeft, bg="beige", text="MSSV/MSGV", font=("Times New Roman", 12, "bold"))
        lblMSSV.grid(row=2, column=0, sticky=W, padx=10, pady=5)
        txtMSSV = Entry(DataFrameLeft, font=("Times New Roman", 12, "bold"), textvariable=self.mssv_var, width=20)
        txtMSSV.grid(row=2, column=1, padx=10, pady=5)

        lblHo = Label(DataFrameLeft, bg="beige", text="Họ", font=("Times New Roman", 12, "bold"))
        lblHo.grid(row=3, column=0, sticky=W, padx=10, pady=5)
        txtHo = Entry(DataFrameLeft, font=("Times New Roman", 12, "bold"), textvariable=self.ho_var, width=20)
        txtHo.grid(row=3, column=1, padx=10, pady=5)

        lblTen = Label(DataFrameLeft, bg="beige", text="Tên", font=("Times New Roman", 12, "bold"))
        lblTen.grid(row=4, column=0, sticky=W, padx=10, pady=5)
        txtTen = Entry(DataFrameLeft, font=("Times New Roman", 12, "bold"), textvariable=self.ten_var, width=20)
        txtTen.grid(row=4, column=1, padx=10, pady=5)

        lblSoNha = Label(DataFrameLeft, bg="beige", text="Số nhà", font=("Times New Roman", 12, "bold"))
        lblSoNha.grid(row=5, column=0, sticky=W, padx=10, pady=5)
        txtSoNha = Entry(DataFrameLeft, font=("Times New Roman", 12, "bold"), textvariable=self.sonha_var, width=20)
        txtSoNha.grid(row=5, column=1, padx=10, pady=5)

        lblTenDuong = Label(DataFrameLeft, bg="beige", text="Tên đường", font=("Times New Roman", 12, "bold"))
        lblTenDuong.grid(row=6, column=0, sticky=W, padx=10, pady=5)
        txtTenDuong = Entry(DataFrameLeft, font=("Times New Roman", 12, "bold"), textvariable=self.tenduong_var,
                            width=20)
        txtTenDuong.grid(row=6, column=1, padx=10, pady=5)

        lblThanhPho = Label(DataFrameLeft, bg="beige", text="Thành phố", font=("Times New Roman", 12, "bold"))
        lblThanhPho.grid(row=7, column=0, sticky=W, padx=10, pady=5)
        txtThanhPho = Entry(DataFrameLeft, font=("Times New Roman", 12, "bold"), textvariable=self.thanhpho_var,
                            width=20)
        txtThanhPho.grid(row=7, column=1, padx=10, pady=5)

        lblSDT = Label(DataFrameLeft, bg="beige", text="Số điện thoại", font=("Times New Roman", 12, "bold"))
        lblSDT.grid(row=8, column=0, sticky=W, padx=10, pady=5)
        txtSDT = Entry(DataFrameLeft, font=("Times New Roman", 12, "bold"), textvariable=self.sdt_var, width=20)
        txtSDT.grid(row=8, column=1, padx=10, pady=5)

        # =========================================================================
        # CỘT 2: THÔNG TIN SÁCH
        # =========================================================================
        lblMSS = Label(DataFrameLeft, bg="beige", text="Mã số sách", font=("Times New Roman", 12, "bold"))
        lblMSS.grid(row=0, column=2, sticky=W, padx=(25, 10), pady=5)
        txtMSS = Entry(DataFrameLeft, font=("Times New Roman", 12, "bold"), textvariable=self.mssach_var, width=20,
                       state="readonly")
        txtMSS.grid(row=0, column=3, padx=10, pady=5)

        lblTenSach = Label(DataFrameLeft, bg="beige", text="Tên sách", font=("Times New Roman", 12, "bold"))
        lblTenSach.grid(row=1, column=2, sticky=W, padx=(25, 10), pady=5)
        txtTenSach = Entry(DataFrameLeft, font=("Times New Roman", 12, "bold"), textvariable=self.tensach_var, width=20,
                           state="readonly")
        txtTenSach.grid(row=1, column=3, padx=10, pady=5)

        lblTacgia = Label(DataFrameLeft, bg="beige", text="Tác giả", font=("Times New Roman", 12, "bold"))
        lblTacgia.grid(row=2, column=2, sticky=W, padx=(25, 10), pady=5)
        txtTacgia = Entry(DataFrameLeft, font=("Times New Roman", 12, "bold"), textvariable=self.tacgia_var, width=20,
                          state="readonly")
        txtTacgia.grid(row=2, column=3, padx=10, pady=5)

        lblNamXB = Label(DataFrameLeft, bg="beige", text="Năm xuất bản", font=("Times New Roman", 12, "bold"))
        lblNamXB.grid(row=3, column=2, sticky=W, padx=(25, 10), pady=5)
        txtNamXB = Entry(DataFrameLeft, font=("Times New Roman", 12, "bold"), textvariable=self.namxb_var, width=20,
                         state="readonly")
        txtNamXB.grid(row=3, column=3, padx=10, pady=5)

        lblNhaXB = Label(DataFrameLeft, bg="beige", text="Nhà xuất bản", font=("Times New Roman", 12, "bold"))
        lblNhaXB.grid(row=4, column=2, sticky=W, padx=(25, 10), pady=5)
        txtNhaXB = Entry(DataFrameLeft, font=("Times New Roman", 12, "bold"), textvariable=self.nhaxb_var, width=20,
                         state="readonly")
        txtNhaXB.grid(row=4, column=3, padx=10, pady=5)

        # =========================================================================
        # CỘT 3: THÔNG TIN GIAO DỊCH / MƯỢN
        # =========================================================================
        lblMaMuon = Label(DataFrameLeft, bg="beige", text="Mã phiếu mượn", font=("Times New Roman", 12, "bold"))
        lblMaMuon.grid(row=0, column=4, sticky=W, padx=(25, 10), pady=5)
        txtMaMuon = Entry(DataFrameLeft, font=("Times New Roman", 12, "bold"), textvariable=self.mamuon_var, width=20,
                          state="readonly", fg="blue")
        txtMaMuon.grid(row=0, column=5, padx=10, pady=5)

        lbl_Ngaymuon = Label(DataFrameLeft, bg="beige", text="Ngày mượn", font=("Times New Roman", 12, "bold"))
        lbl_Ngaymuon.grid(row=1, column=4, sticky=W, padx=(25, 10), pady=5)
        txt_Ngaymuon = Entry(DataFrameLeft, font=("Times New Roman", 12, "bold"), textvariable=self.ngaymuonsach_var,
                             width=20, state="readonly")
        txt_Ngaymuon.grid(row=1, column=5, padx=10, pady=5)

        lbl_Ngaytra = Label(DataFrameLeft, bg="beige", text="Ngày trả thực tế", font=("Times New Roman", 12, "bold"))
        lbl_Ngaytra.grid(row=2, column=4, sticky=W, padx=(25, 10), pady=5)
        txt_Ngaytra = Entry(DataFrameLeft, font=("Times New Roman", 12, "bold"), textvariable=self.ngaytrasach_var,
                            width=20, state="readonly")
        txt_Ngaytra.grid(row=2, column=5, padx=10, pady=5)

        lbl_Songaymuon = Label(DataFrameLeft, bg="beige", text="Số ngày mượn", font=("Times New Roman", 12, "bold"))
        lbl_Songaymuon.grid(row=3, column=4, sticky=W, padx=(25, 10), pady=5)
        txt_Songaymuon = Entry(DataFrameLeft, font=("Times New Roman", 12, "bold"), textvariable=self.songaymuon_var,
                               width=20, state="readonly")
        txt_Songaymuon.grid(row=3, column=5, padx=10, pady=5)

        lbl_Phitramuon = Label(DataFrameLeft, bg="beige", text="Phí trả muộn", font=("Times New Roman", 12, "bold"))
        lbl_Phitramuon.grid(row=4, column=4, sticky=W, padx=(25, 10), pady=5)
        txt_Phitramuon = Entry(DataFrameLeft, font=("Times New Roman", 12, "bold"), textvariable=self.phitramuon_var,
                               width=20, state="readonly")
        txt_Phitramuon.grid(row=4, column=5, padx=10, pady=5)

        lbl_Ngayhethan = Label(DataFrameLeft, bg="beige", text="Ngày hết hạn", font=("Times New Roman", 12, "bold"))
        lbl_Ngayhethan.grid(row=5, column=4, sticky=W, padx=(25, 10), pady=5)
        txt_Ngayhethan = Entry(DataFrameLeft, font=("Times New Roman", 12, "bold"), textvariable=self.ngayhethan_var,
                               width=20, state="readonly")
        txt_Ngayhethan.grid(row=5, column=5, padx=10, pady=5)

        lbl_Phimuon = Label(DataFrameLeft, bg="beige", text="Phí mượn", font=("Times New Roman", 12, "bold"))
        lbl_Phimuon.grid(row=6, column=4, sticky=W, padx=(25, 10), pady=5)
        txt_Phimuon = Entry(DataFrameLeft, font=("Times New Roman", 12, "bold"), textvariable=self.phimuon_var,
                            width=20, state="readonly")
        txt_Phimuon.grid(row=6, column=5, padx=10, pady=5)

        lbl_Trangthai = Label(DataFrameLeft, bg="beige", text="Trạng thái", font=("Times New Roman", 12, "bold"))
        lbl_Trangthai.grid(row=7, column=4, sticky=W, padx=(25, 10), pady=5)
        self.txt_Trangthai = Entry(DataFrameLeft, font=("Times New Roman", 12, "bold"), textvariable=self.trangthai_var,
                                   width=20, state="readonly", fg="red")
        self.txt_Trangthai.grid(row=7, column=5, padx=10, pady=5)

        DataFrameBetween = LabelFrame(frame, text="Danh mục sách", bg="beige", fg="Green", bd=12, padx=20, relief=RIDGE,
                                      font=("Times New Roman", 12, "bold"))
        DataFrameBetween.place(x=1030, y=5, width=220, height=410)

        Thanhcuon = Scrollbar(DataFrameBetween)
        Thanhcuon.grid(row=0, column=1, sticky="ns")

        self.listbox = Listbox(DataFrameBetween, font=("Times New Roman", 12, "bold"), width=16, height=18)
        self.listbox.bind("<<ListboxSelect>>", self.LuaChonSach)
        self.listbox.grid(row=0, column=0, padx=4)
        Thanhcuon.config(command=self.listbox.yview)

        DataFrameRight = LabelFrame(frame, text="Thông tin", bg="beige", fg="Green", bd=12, padx=20, relief=RIDGE,
                                    font=("Times New Roman", 12, "bold"))
        DataFrameRight.place(x=1260, y=5, width=280, height=410)

        self.txtBox = Text(DataFrameRight, font=("Times New Roman", 12), width=30, height=18, padx=5, pady=5)
        self.txtBox.grid(row=0, column=2)

        # Button Frame
        FrameButton = Frame(self.root, bd=12, relief=RIDGE, padx=20, bg="beige")
        FrameButton.place(x=0, y=590, width=1560, height=70)

        btnTaodulieu = Button(FrameButton, command=self.taodulieu, text="Lưu", font=("Times New Roman", 15, "bold"),
                              width=16, bg="lightgreen", fg="black")
        btnTaodulieu.grid(row=0, column=0, padx=10, pady=5)

        btnHiendulieu = Button(FrameButton, command=self.showdulieu, text="Hiện", font=("Times New Roman", 15, "bold"),
                               width=16, bg="lightgreen", fg="black")
        btnHiendulieu.grid(row=0, column=1, padx=10, pady=5)

        btnCapnhap = Button(FrameButton, command=self.capnhap, text="Cập nhập", font=("Times New Roman", 15, "bold"),
                            width=16, bg="lightgreen", fg="black")
        btnCapnhap.grid(row=0, column=2, padx=10, pady=5)

        btnXoadulieu = Button(FrameButton, command=self.xoa, text="Xóa", font=("Times New Roman", 15, "bold"), width=16,
                              bg="lightgreen", fg="black")
        btnXoadulieu.grid(row=0, column=3, padx=10, pady=5)

        btnTrasach = Button(FrameButton, command=self.trasach, text="Trả sách", font=("Times New Roman", 15, "bold"),
                            width=16, bg="#ffb347", fg="black")
        btnTrasach.grid(row=0, column=4, padx=10, pady=5)

        btnThoat = Button(FrameButton, command=self.thoat, text="Thoát", font=("Times New Roman", 15, "bold"), width=16,
                          bg="lightgreen", fg="black")
        btnThoat.grid(row=0, column=5, padx=10, pady=5)

        # Thông tin Frame (Bảng dữ liệu + Tìm Kiếm & Lọc)
        FrameThongtin = Frame(self.root, bd=12, relief=RIDGE, padx=20, bg="beige")
        FrameThongtin.place(x=0, y=660, width=1560, height=300)

        lblSearch = Label(FrameThongtin, text="🔎 Tìm MSSV:", bg="beige", font=("Times New Roman", 13, "bold"),
                          fg="darkgreen")
        lblSearch.place(x=1, y=10)

        self.txtSearch = Entry(FrameThongtin, font=("Times New Roman", 13), width=20, bd=2)
        self.txtSearch.place(x=140, y=8)

        btnSearch = Button(FrameThongtin, text="Tìm", command=self.timkiem, font=("Times New Roman", 12, "bold"),
                           bg="lightgreen", width=10)
        btnSearch.place(x=320, y=5)

        lblLoc = Label(FrameThongtin, text="📊 Lọc Trạng thái:", bg="beige", font=("Times New Roman", 13, "bold"),
                       fg="darkgreen")
        lblLoc.place(x=450, y=10)

        self.cboLoc = ttk.Combobox(FrameThongtin, font=("Times New Roman", 13), state="readonly", width=15)
        # Bổ sung trạng thái Trễ hạn vào Combobox Lọc
        self.cboLoc["values"] = ("Tất cả", "Đang mượn", "Trễ hạn", "Đã trả")
        self.cboLoc.current(0)
        self.cboLoc.place(x=630, y=10)
        self.cboLoc.bind("<<ComboboxSelected>>", self.loc_dulieu)

        btnShowAll = Button(FrameThongtin, text="🔄 Tải lại & Tạo Mới", command=self.lam_moi_all,
                            font=("Times New Roman", 12, "bold"), bg="lightgreen", width=20)
        btnShowAll.place(x=830, y=5)

        Table_FrameThongtin = Frame(FrameThongtin, bd=6, relief=RIDGE, bg="beige")
        Table_FrameThongtin.place(x=0, y=50, width=1510, height=210)

        xthanhcuon = ttk.Scrollbar(Table_FrameThongtin, orient=HORIZONTAL)
        ythanhcuon = ttk.Scrollbar(Table_FrameThongtin, orient=VERTICAL)

        self.thuvien_table = ttk.Treeview(Table_FrameThongtin, columns=(
            "mamuon", "chucvu", "mathuvien", "mssv_msgv", "ho", "ten", "sonha", "tenduong", "thanhpho", "sdt",
            "masach", "tensach", "tacgia", "namxb", "nhaxb", "ngaymuon", "ngaytra", "songaymuon", "phitramuon",
            "ngayhethan", "phimuon", "trangthai"
        ), show='headings')

        xthanhcuon.pack(side=BOTTOM, fill=X)
        ythanhcuon.pack(side=RIGHT, fill=Y)
        xthanhcuon.config(command=self.thuvien_table.xview)
        ythanhcuon.config(command=self.thuvien_table.yview)

        self.thuvien_table.heading("mamuon", text="Mã phiếu")
        self.thuvien_table.heading("chucvu", text="Chức vụ")
        self.thuvien_table.heading("mathuvien", text="Mã số thư viện")
        self.thuvien_table.heading("mssv_msgv", text="MSSV/MSGV")
        self.thuvien_table.heading("ho", text="Họ")
        self.thuvien_table.heading("ten", text="Tên")
        self.thuvien_table.heading("sonha", text="Số nhà")
        self.thuvien_table.heading("tenduong", text="Tên đường")
        self.thuvien_table.heading("thanhpho", text="Thành phố")
        self.thuvien_table.heading("sdt", text="Số điện thoại")
        self.thuvien_table.heading("masach", text="Mã số sách")
        self.thuvien_table.heading("tensach", text="Tên sách")
        self.thuvien_table.heading("tacgia", text="Tác giả")
        self.thuvien_table.heading("namxb", text="Năm XB")
        self.thuvien_table.heading("nhaxb", text="Nhà XB")
        self.thuvien_table.heading("ngaymuon", text="Ngày mượn")
        self.thuvien_table.heading("ngaytra", text="Ngày trả thực tế")
        self.thuvien_table.heading("songaymuon", text="Số ngày mượn")
        self.thuvien_table.heading("phitramuon", text="Phí trả muộn")
        self.thuvien_table.heading("ngayhethan", text="Ngày hết hạn")
        self.thuvien_table.heading("phimuon", text="Phí mượn")
        self.thuvien_table.heading("trangthai", text="Trạng thái")

        self.thuvien_table.pack(fill=BOTH, expand=1)

        self.thuvien_table.column("mamuon", width=100)
        self.thuvien_table.column("chucvu", width=120)
        self.thuvien_table.column("mathuvien", width=110)
        self.thuvien_table.column("mssv_msgv", width=150)
        self.thuvien_table.column("ho", width=150)
        self.thuvien_table.column("ten", width=100)
        self.thuvien_table.column("sonha", width=100)
        self.thuvien_table.column("tenduong", width=150)
        self.thuvien_table.column("thanhpho", width=120)
        self.thuvien_table.column("sdt", width=120)
        self.thuvien_table.column("masach", width=100)
        self.thuvien_table.column("tensach", width=180)
        self.thuvien_table.column("tacgia", width=180)
        self.thuvien_table.column("namxb", width=100)
        self.thuvien_table.column("nhaxb", width=150)
        self.thuvien_table.column("ngaymuon", width=150)
        self.thuvien_table.column("ngaytra", width=150)
        self.thuvien_table.column("songaymuon", width=100)
        self.thuvien_table.column("phitramuon", width=150)
        self.thuvien_table.column("ngayhethan", width=150)
        self.thuvien_table.column("phimuon", width=140)
        self.thuvien_table.column("trangthai", width=120)

        self.load_listbox_sach()
        self.fetchData()
        self.thuvien_table.bind("<ButtonRelease-1>", self.getCursor)
        self.reset()

    # ================= CÁC HÀM XỬ LÝ DATABASE & LOGIC =================

    def connect_db(self):
        try:
            return mysql.connector.connect(host="localhost", user="root", passwd="", database="ltud")
        except Exception as ex:
            messagebox.showerror("Lỗi CSDL",
                                 f"Không thể kết nối đến Database.\nVui lòng bật XAMPP MySQL!\nChi tiết: {ex}")
            return None

    def load_listbox_sach(self):
        self.db_books_data = {}
        self.listbox.delete(0, END)
        conn = self.connect_db()
        if conn:
            cursor = conn.cursor()
            query = """
                SELECT s.MaSoSach, s.TenSach, s.NamXuatBan, n.TenNXB, 
                       GROUP_CONCAT(CONCAT(IFNULL(t.Ho,''), ' ', IFNULL(t.Ten,'')) SEPARATOR ', ') as TacGia
                FROM SACH s
                LEFT JOIN NHA_XUAT_BAN n ON s.MaNXB = n.MaNXB
                LEFT JOIN SACH_TAC_GIA st ON s.MaSoSach = st.MaSoSach
                LEFT JOIN TAC_GIA t ON st.MaTacGia = t.MaTacGia
                GROUP BY s.MaSoSach
            """
            cursor.execute(query)
            rows = cursor.fetchall()
            for row in rows:
                masach = row[0]
                tensach = row[1]
                namxb = row[2]
                tennxb = row[3]
                tacgia = row[4]
                self.db_books_data[tensach] = (masach, tacgia, "20000", namxb, tennxb)
                self.listbox.insert(END, tensach)
            conn.close()

    def generate_mathuvien(self):
        conn = self.connect_db()
        if not conn: return "MTV001"
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT MaThuVien FROM DOC_GIA")
            rows = cursor.fetchall()
            conn.close()
            max_id = 0
            for r in rows:
                match = re.search(r'\d+', r[0])
                if match:
                    val = int(match.group())
                    if val > max_id:
                        max_id = val
            return f"MTV{max_id + 1:03d}"
        except Exception:
            return "MTV001"

    def generate_mamuon(self):
        conn = self.connect_db()
        if not conn: return "PM001"
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT MaPhieuMuon FROM PHIEU_MUON")
            rows = cursor.fetchall()
            conn.close()
            max_id = 0
            for r in rows:
                if r[0]:
                    match = re.search(r'\d+', str(r[0]))
                    if match:
                        val = int(match.group())
                        if val > max_id:
                            max_id = val
            return f"PM{max_id + 1:03d}"
        except Exception:
            return "PM001"

    def validate_input(self):
        if self.mstv_var.get().strip() == "" or self.mssv_var.get().strip() == "" or self.mssach_var.get().strip() == "":
            messagebox.showerror("Lỗi", "Vui lòng nhập đủ thông tin và CHỌN SÁCH trong danh mục!")
            return False
        if not self.mstv_var.get().isalnum() or not self.mssv_var.get().isalnum():
            messagebox.showerror("Lỗi", "Mã thư viện và MSSV chỉ được chứa CHỮ và SỐ!")
            return False
        if self.ho_var.get().strip() == "" or self.ten_var.get().strip() == "":
            messagebox.showerror("Lỗi", "Vui lòng nhập đầy đủ Họ và Tên!")
            return False
        if not self.sdt_var.get().isdigit() and self.sdt_var.get().strip() != "":
            messagebox.showerror("Lỗi", "Số điện thoại chỉ được chứa các chữ số!")
            return False
        return True

    def kiem_tra_sach_dang_muon(self, masach):
        conn = self.connect_db()
        if not conn: return None
        try:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * FROM CHI_TIET_MUON WHERE MaSoSach=%s AND NgayTraThucTe IS NULL",
                (masach,))
            result = cursor.fetchone()
            conn.close()
            return result
        except Exception as ex:
            print(f"Lỗi truy vấn DB: {ex}")
            return None

    def LuaChonSach(self, event=""):
        if not self.listbox.curselection():
            return

        try:
            value = str(self.listbox.get(self.listbox.curselection()))
        except Exception:
            return

        if value not in self.db_books_data:
            return

        book_info = self.db_books_data[value]

        d1 = datetime.datetime.today()
        # Áp dụng tham số cấu hình MAX_NGAY_MUON
        d2 = datetime.timedelta(days=self.MAX_NGAY_MUON)
        d3 = d1 + d2

        self.mssach_var.set(book_info[0])
        self.tensach_var.set(value)
        self.tacgia_var.set(book_info[1])
        self.phimuon_var.set(book_info[2])
        self.namxb_var.set(book_info[3])
        self.nhaxb_var.set(book_info[4])

        if self.kiem_tra_sach_dang_muon(self.mssach_var.get()):
            messagebox.showerror("Lỗi", "Sách này đang được mượn, vui lòng chọn sách khác!")
            self.mssach_var.set("");
            self.tensach_var.set("");
            self.tacgia_var.set("")
            self.phimuon_var.set("");
            self.namxb_var.set("");
            self.nhaxb_var.set("")
            return

        self.ngaymuonsach_var.set(d1.strftime("%d/%m/%Y %H:%M:%S"))
        self.ngayhethan_var.set(d3.strftime("%d/%m/%Y %H:%M:%S"))
        # Áp dụng tham số cấu hình MAX_NGAY_MUON
        self.songaymuon_var.set(str(self.MAX_NGAY_MUON))
        self.ngaytrasach_var.set("")
        self.phitramuon_var.set("0")
        self.trangthai_var.set("Đang mượn")
        self.phimuon_var.set(book_info[2])
        self.txt_Trangthai.config(fg="red")

    def trasach(self):
        if self.mamuon_var.get() == "":
            messagebox.showerror("Lỗi", "Vui lòng chọn một phiếu mượn ở bảng dưới để trả sách!")
            return
        if self.ngaytrasach_var.get() != "":
            messagebox.showinfo("Thông báo", "Sách này đã được trả từ trước rồi!")
            return

        confirm = messagebox.askyesno("Xác nhận", "Bạn có chắc chắn muốn xác nhận trả sách?")
        if not confirm:
            return

        hom_nay = datetime.datetime.today()
        self.ngaytrasach_var.set(hom_nay.strftime("%d/%m/%Y %H:%M:%S"))
        self.trangthai_var.set("Đã trả")
        self.txt_Trangthai.config(fg="green")

        try:
            ngay_het_han = datetime.datetime.strptime(self.ngayhethan_var.get(), "%d/%m/%Y %H:%M:%S")
            delta = hom_nay - ngay_het_han
            so_ngay_tre = delta.days

            if so_ngay_tre > 0:
                # Áp dụng tham số cấu hình PHI_PHAT_NGAY
                phi_phat = so_ngay_tre * self.PHI_PHAT_NGAY
                self.phitramuon_var.set(str(phi_phat))
                messagebox.showwarning("Trễ hạn", f"Độc giả trả trễ {so_ngay_tre} ngày.\nPhí phạt: {phi_phat:,} VNĐ")
            else:
                self.phitramuon_var.set("0")
                messagebox.showinfo("Thành công", "Đã trả sách đúng hạn!")
        except Exception as ex:
            print(f"Lỗi xử lý ngày: {ex}")
            self.phitramuon_var.set("0")

        self.capnhap(is_return=True)

    def taodulieu(self):
        if not self.validate_input():
            return

        conn = self.connect_db()
        if not conn: return

        # BỔ SUNG PHÒNG THỦ: KIỂM TRA HẠN MỨC VÀ NỢ XẤU
        try:
            myCursor = conn.cursor()

            # 1. Kiểm tra nợ xấu (Có cuốn nào quá hạn chưa trả không?)
            sql_noxau = """
                SELECT pm.NgayMuon
                FROM PHIEU_MUON pm
                JOIN CHI_TIET_MUON ct ON pm.MaPhieuMuon = ct.MaPhieuMuon
                WHERE pm.MaThuVien = %s AND ct.NgayTraThucTe IS NULL
            """
            myCursor.execute(sql_noxau, (self.mstv_var.get(),))
            active_borrows = myCursor.fetchall()

            for row in active_borrows:
                ngay_muon_db = row[0]  # Đây là datetime object
                if ngay_muon_db + datetime.timedelta(days=self.MAX_NGAY_MUON) < datetime.datetime.now():
                    messagebox.showerror("Từ chối mượn",
                                         "LỖI NỢ XẤU!\nĐộc giả này đang ôm sách TRỄ HẠN chưa trả.\nVui lòng trả sách cũ trước khi mượn cuốn mới.")
                    conn.close()
                    return

            # 2. Kiểm tra hạn mức mượn (Quota)
            if len(active_borrows) >= self.MAX_SACH_MUON:
                messagebox.showerror("Từ chối mượn",
                                     f"VƯỢT HẠN MỨC!\nĐộc giả này đã mượn tối đa {self.MAX_SACH_MUON} cuốn sách.\nVui lòng trả bớt sách trước khi mượn tiếp.")
                conn.close()
                return

        except Exception as e:
            pass  # Bỏ qua lỗi truy vấn phụ để chương trình đi tiếp

        try:
            myCursor = conn.cursor()
            myCursor.execute("SET FOREIGN_KEY_CHECKS=0")

            ngay_muon_sql = None
            if self.ngaymuonsach_var.get():
                ngay_muon_sql = datetime.datetime.strptime(self.ngaymuonsach_var.get(), "%d/%m/%Y %H:%M:%S").strftime(
                    "%Y-%m-%d %H:%M:%S")
            ngay_tra_sql = None
            if self.ngaytrasach_var.get():
                ngay_tra_sql = datetime.datetime.strptime(self.ngaytrasach_var.get(), "%d/%m/%Y %H:%M:%S").strftime(
                    "%Y-%m-%d %H:%M:%S")

            ma_diachi = "DC_" + self.mssv_var.get()
            sql_diachi = "INSERT IGNORE INTO DIACHI_DOCGIA (MaDiaChi, SoNha, TenDuong, ThanhPho) VALUES (%s,%s,%s,%s)"
            myCursor.execute(sql_diachi,
                             (ma_diachi, self.sonha_var.get(), self.tenduong_var.get(), self.thanhpho_var.get()))

            sql_docgia = "INSERT IGNORE INTO DOC_GIA (MaDinhDanh, MaThuVien, ChucVu, Ho, Ten, SDT, MaDiaChi) VALUES (%s,%s,%s,%s,%s,%s,%s)"
            myCursor.execute(sql_docgia,
                             (self.mssv_var.get(), self.mstv_var.get(), self.chucvu_var.get(), self.ho_var.get(),
                              self.ten_var.get(), self.sdt_var.get(), ma_diachi))

            sql_phieu = "INSERT IGNORE INTO PHIEU_MUON (MaPhieuMuon, NgayMuon, MaThuThu, MaThuVien) VALUES (%s,%s,%s,%s)"
            myCursor.execute(sql_phieu,
                             (self.mamuon_var.get(), ngay_muon_sql, 'TT01', self.mstv_var.get()))

            sql_chitiet = "INSERT IGNORE INTO CHI_TIET_MUON (MaPhieuMuon, MaSoSach, NgayTraThucTe) VALUES (%s,%s,%s)"
            myCursor.execute(sql_chitiet, (self.mamuon_var.get(), self.mssach_var.get(), ngay_tra_sql))

            myCursor.execute("SET FOREIGN_KEY_CHECKS=1")
            conn.commit()
            conn.close()
            self.fetchData()
            messagebox.showinfo("Thành Công", "Tạo Thành Công Phiếu Mượn")
            self.reset()
        except Exception as ex:
            messagebox.showerror("Lỗi CSDL", f"Lỗi khi lưu dữ liệu:\n{ex}")

    def capnhap(self, is_return=False):
        if self.ngaytrasach_var.get() != "" and not is_return:
            messagebox.showerror("Lỗi", "Không thể chỉnh sửa sau khi đã trả sách!")
            return
        if not is_return and not self.validate_input():
            return
        conn = self.connect_db()
        if not conn: return
        try:
            myCursor = conn.cursor()
            myCursor.execute("SET FOREIGN_KEY_CHECKS=0")

            ngay_muon_sql = None
            if self.ngaymuonsach_var.get():
                ngay_muon_sql = datetime.datetime.strptime(self.ngaymuonsach_var.get(), "%d/%m/%Y %H:%M:%S").strftime(
                    "%Y-%m-%d %H:%M:%S")
            ngay_tra_sql = None
            if self.ngaytrasach_var.get():
                ngay_tra_sql = datetime.datetime.strptime(self.ngaytrasach_var.get(), "%d/%m/%Y %H:%M:%S").strftime(
                    "%Y-%m-%d %H:%M:%S")

            ma_diachi = "DC_" + self.mssv_var.get()
            myCursor.execute("UPDATE DIACHI_DOCGIA SET SoNha=%s, TenDuong=%s, ThanhPho=%s WHERE MaDiaChi=%s",
                             (self.sonha_var.get(), self.tenduong_var.get(), self.thanhpho_var.get(), ma_diachi))

            myCursor.execute(
                "UPDATE DOC_GIA SET ChucVu=%s, MaThuVien=%s, Ho=%s, Ten=%s, SDT=%s WHERE MaDinhDanh=%s",
                (self.chucvu_var.get(), self.mstv_var.get(), self.ho_var.get(), self.ten_var.get(), self.sdt_var.get(),
                 self.mssv_var.get()))

            myCursor.execute("UPDATE PHIEU_MUON SET NgayMuon=%s, MaThuVien=%s WHERE MaPhieuMuon=%s",
                             (ngay_muon_sql, self.mstv_var.get(), self.mamuon_var.get()))

            myCursor.execute("UPDATE CHI_TIET_MUON SET NgayTraThucTe=%s, MaSoSach=%s WHERE MaPhieuMuon=%s",
                             (ngay_tra_sql, self.mssach_var.get(), self.mamuon_var.get()))

            myCursor.execute("SET FOREIGN_KEY_CHECKS=1")
            conn.commit()
            conn.close()
            self.fetchData()
            if not is_return:
                messagebox.showinfo("Thành công", "Dữ Liệu Đã Được Cập Nhật")
        except Exception as ex:
            messagebox.showerror("Lỗi CSDL", f"Lỗi khi cập nhật:\n{ex}")

    def process_rows_for_ui(self, rows):
        processed = []
        for row in rows:
            row_list = list(row)
            ngaymuon = str(row_list[15]) if row_list[15] else ""
            ngaytra = str(row_list[16]) if row_list[16] else ""

            ngayhethan = ""
            trangthai = ""
            if ngaymuon != "" and ngaymuon != "None":
                try:
                    d1 = datetime.datetime.strptime(ngaymuon, "%d/%m/%Y %H:%M:%S")
                    d_hethan = d1 + datetime.timedelta(days=self.MAX_NGAY_MUON)
                    ngayhethan = d_hethan.strftime("%d/%m/%Y %H:%M:%S")

                    if ngaytra != "" and ngaytra != "None":
                        trangthai = "Đã trả"
                    else:
                        if datetime.datetime.today() > d_hethan:
                            trangthai = "Trễ hạn"
                        else:
                            trangthai = "Đang mượn"
                except:
                    pass

            tensach = str(row_list[11]) if row_list[11] else ""
            phimuon = "0"
            if tensach in self.db_books_data:
                phimuon = str(self.db_books_data[tensach][2])

            phitramuon = "0"
            songaymuon = str(self.MAX_NGAY_MUON)
            if trangthai == "Đã trả" and ngayhethan != "":
                try:
                    d_tra = datetime.datetime.strptime(ngaytra, "%d/%m/%Y %H:%M:%S")
                    d_hethan_obj = datetime.datetime.strptime(ngayhethan, "%d/%m/%Y %H:%M:%S")
                    delta = d_tra - d_hethan_obj
                    if delta.days > 0:
                        phitramuon = str(delta.days * self.PHI_PHAT_NGAY)
                except:
                    pass

            row_list.extend([songaymuon, phitramuon, ngayhethan, phimuon, trangthai])
            processed.append(row_list)
        return processed

    def fetchData(self):
        conn = self.connect_db()
        if not conn: return
        try:
            myCursor = conn.cursor()
            query = """
                SELECT pm.MaPhieuMuon, dg.ChucVu, dg.MaThuVien, dg.MaDinhDanh, dg.Ho, dg.Ten, dc.SoNha, dc.TenDuong, dc.ThanhPho, dg.SDT,
                       ct.MaSoSach, s.TenSach, tg.Ho, s.NamXuatBan, nxb.TenNXB, 
                       DATE_FORMAT(pm.NgayMuon, '%d/%m/%Y %H:%i:%s'), 
                       DATE_FORMAT(ct.NgayTraThucTe, '%d/%m/%Y %H:%i:%s')
                FROM PHIEU_MUON pm
                LEFT JOIN DOC_GIA dg ON pm.MaThuVien = dg.MaThuVien
                LEFT JOIN DIACHI_DOCGIA dc ON dg.MaDiaChi = dc.MaDiaChi
                LEFT JOIN CHI_TIET_MUON ct ON pm.MaPhieuMuon = ct.MaPhieuMuon
                LEFT JOIN SACH s ON ct.MaSoSach = s.MaSoSach
                LEFT JOIN NHA_XUAT_BAN nxb ON s.MaNXB = nxb.MaNXB
                LEFT JOIN SACH_TAC_GIA stg ON s.MaSoSach = stg.MaSoSach
                LEFT JOIN TAC_GIA tg ON stg.MaTacGia = tg.MaTacGia
            """
            myCursor.execute(query)
            rows = myCursor.fetchall()
            if len(rows) != 0:
                self.thuvien_table.delete(*self.thuvien_table.get_children())
                processed_rows = self.process_rows_for_ui(rows)
                for i in processed_rows:
                    self.thuvien_table.insert("", END, values=i)
            conn.close()
        except Exception as ex:
            print(f"Lỗi Fetch: {ex}")

    def timkiem(self):
        mssv = self.txtSearch.get().strip()
        if mssv == "":
            messagebox.showerror("Lỗi", "Vui lòng nhập MSSV/MSGV cần tìm vào ô trống!")
            return
        conn = self.connect_db()
        if not conn: return
        try:
            myCursor = conn.cursor()
            query = """
                SELECT pm.MaPhieuMuon, dg.ChucVu, dg.MaThuVien, dg.MaDinhDanh, dg.Ho, dg.Ten, dc.SoNha, dc.TenDuong, dc.ThanhPho, dg.SDT,
                       ct.MaSoSach, s.TenSach, tg.Ho, s.NamXuatBan, nxb.TenNXB, 
                       DATE_FORMAT(pm.NgayMuon, '%%d/%%m/%%Y %%H:%%i:%%s'), 
                       DATE_FORMAT(ct.NgayTraThucTe, '%%d/%%m/%%Y %%H:%%i:%%s')
                FROM PHIEU_MUON pm
                LEFT JOIN DOC_GIA dg ON pm.MaThuVien = dg.MaThuVien
                LEFT JOIN DIACHI_DOCGIA dc ON dg.MaDiaChi = dc.MaDiaChi
                LEFT JOIN CHI_TIET_MUON ct ON pm.MaPhieuMuon = ct.MaPhieuMuon
                LEFT JOIN SACH s ON ct.MaSoSach = s.MaSoSach
                LEFT JOIN NHA_XUAT_BAN nxb ON s.MaNXB = nxb.MaNXB
                LEFT JOIN SACH_TAC_GIA stg ON s.MaSoSach = stg.MaSoSach
                LEFT JOIN TAC_GIA tg ON stg.MaTacGia = tg.MaTacGia
                WHERE dg.MaDinhDanh LIKE %s
            """
            myCursor.execute(query, ('%' + mssv + '%',))
            rows = myCursor.fetchall()
            self.thuvien_table.delete(*self.thuvien_table.get_children())
            if len(rows) != 0:
                processed_rows = self.process_rows_for_ui(rows)
                for i in processed_rows:
                    self.thuvien_table.insert("", END, values=i)
            else:
                messagebox.showinfo("Thông báo", "Không tìm thấy hồ sơ mượn sách nào của định danh này!")
            conn.close()
        except Exception as ex:
            messagebox.showerror("Lỗi CSDL", f"Lỗi khi tìm kiếm: {ex}")

    def loc_dulieu(self, event=""):
        trang_thai = self.cboLoc.get()
        conn = self.connect_db()
        if not conn: return
        try:
            myCursor = conn.cursor()
            base_query = """
                SELECT pm.MaPhieuMuon, dg.ChucVu, dg.MaThuVien, dg.MaDinhDanh, dg.Ho, dg.Ten, dc.SoNha, dc.TenDuong, dc.ThanhPho, dg.SDT,
                       ct.MaSoSach, s.TenSach, tg.Ho, s.NamXuatBan, nxb.TenNXB, 
                       DATE_FORMAT(pm.NgayMuon, '%d/%m/%Y %H:%i:%s'), 
                       DATE_FORMAT(ct.NgayTraThucTe, '%d/%m/%Y %H:%i:%s')
                FROM PHIEU_MUON pm
                LEFT JOIN DOC_GIA dg ON pm.MaThuVien = dg.MaThuVien
                LEFT JOIN DIACHI_DOCGIA dc ON dg.MaDiaChi = dc.MaDiaChi
                LEFT JOIN CHI_TIET_MUON ct ON pm.MaPhieuMuon = ct.MaPhieuMuon
                LEFT JOIN SACH s ON ct.MaSoSach = s.MaSoSach
                LEFT JOIN NHA_XUAT_BAN nxb ON s.MaNXB = nxb.MaNXB
                LEFT JOIN SACH_TAC_GIA stg ON s.MaSoSach = stg.MaSoSach
                LEFT JOIN TAC_GIA tg ON stg.MaTacGia = tg.MaTacGia
            """

            if trang_thai == "Tất cả":
                myCursor.execute(base_query)
            elif trang_thai == "Đang mượn":
                myCursor.execute(base_query + " WHERE ct.NgayTraThucTe IS NULL")
            else:
                myCursor.execute(base_query + " WHERE ct.NgayTraThucTe IS NOT NULL")

            rows = myCursor.fetchall()

            processed_rows = self.process_rows_for_ui(rows)
            self.thuvien_table.delete(*self.thuvien_table.get_children())

            for i in processed_rows:
                if trang_thai == "Tất cả":
                    self.thuvien_table.insert("", END, values=i)
                elif trang_thai == i[21]:
                    self.thuvien_table.insert("", END, values=i)

            conn.close()
        except Exception as ex:
            messagebox.showerror("Lỗi CSDL", f"Lỗi khi lọc dữ liệu: {ex}")

    def lam_moi_all(self):
        self.txtSearch.delete(0, END)
        self.cboLoc.current(0)
        self.load_listbox_sach()
        self.reset()
        self.fetchData()

    def getCursor(self, event=""):
        try:
            cursor_row = self.thuvien_table.focus()
            content = self.thuvien_table.item(cursor_row)
            row = content.get('values', ())
            if not row:
                return

            self.mamuon_var.set(row[0])
            self.chucvu_var.set(row[1])
            self.mstv_var.set(row[2])
            self.mssv_var.set(row[3])
            self.ho_var.set(row[4])
            self.ten_var.set(row[5])
            self.sonha_var.set(row[6])
            self.tenduong_var.set(row[7])
            self.thanhpho_var.set(row[8])
            self.sdt_var.set(row[9])
            self.mssach_var.set(row[10])
            self.tensach_var.set(row[11])
            self.tacgia_var.set(row[12])
            self.namxb_var.set(row[13])
            self.nhaxb_var.set(row[14])
            self.ngaymuonsach_var.set(row[15])
            if row[16] is None or row[16] == "None":
                self.ngaytrasach_var.set("")
            else:
                self.ngaytrasach_var.set(row[16])

            self.songaymuon_var.set(row[17])
            self.phitramuon_var.set(row[18])
            self.ngayhethan_var.set(row[19])
            self.phimuon_var.set(row[20])
            self.trangthai_var.set(row[21])

            if self.trangthai_var.get() == "Đã trả":
                self.txt_Trangthai.config(fg="green")
            elif self.trangthai_var.get() == "Trễ hạn":
                self.txt_Trangthai.config(fg="darkorange")
            else:
                self.txt_Trangthai.config(fg="red")

            if self.trangthai_var.get() == "Đang mượn" or self.trangthai_var.get() == "Trễ hạn":
                self.listbox.config(state=DISABLED)
            else:
                self.listbox.config(state=NORMAL)
        except Exception as ex:
            print(f"Lỗi getCursor: {ex}")

    def showdulieu(self):
        self.txtBox.delete("1.0", END)
        self.txtBox.insert(END, "Mã phiếu: " + self.mamuon_var.get() + "\n")
        self.txtBox.insert(END, "Chức vụ: " + self.chucvu_var.get() + "\n")
        self.txtBox.insert(END, "Mã thẻ: " + self.mstv_var.get() + "\n")
        self.txtBox.insert(END, "Định danh: " + self.mssv_var.get() + "\n")
        self.txtBox.insert(END, "Họ Tên: " + self.ho_var.get() + " " + self.ten_var.get() + "\n")
        self.txtBox.insert(END, "SĐT: " + self.sdt_var.get() + "\n")
        self.txtBox.insert(END, "Địa chỉ: " + self.sonha_var.get() + ", " + self.tenduong_var.get() + "\n")
        self.txtBox.insert(END, "Thành phố: " + self.thanhpho_var.get() + "\n")
        self.txtBox.insert(END, "----------------------------------------\n")
        self.txtBox.insert(END, "Mã sách: " + self.mssach_var.get() + "\n")
        self.txtBox.insert(END, "Tên sách: " + self.tensach_var.get() + "\n")
        self.txtBox.insert(END, "Tác giả: " + self.tacgia_var.get() + "\n")
        self.txtBox.insert(END, "Năm xuất bản: " + self.namxb_var.get() + "\n")
        self.txtBox.insert(END, "Nhà xuất bản: " + self.nhaxb_var.get() + "\n")
        self.txtBox.insert(END, "Ngày mượn: " + self.ngaymuonsach_var.get() + "\n")
        self.txtBox.insert(END, "Ngày trả: " + self.ngaytrasach_var.get() + "\n")

        phi_muon = self.phimuon_var.get() if self.phimuon_var.get() != "" else "0"
        phi_phat = self.phitramuon_var.get() if self.phitramuon_var.get() != "" else "0"

        self.txtBox.insert(END, "Phí trả muộn: " + phi_phat + " VNĐ\n")
        self.txtBox.insert(END, "Phí mượn: " + phi_muon + " VNĐ\n")
        self.txtBox.insert(END, "Trạng thái: " + self.trangthai_var.get() + "\n")

    def reset(self):
        self.mamuon_var.set("")
        self.chucvu_var.set("")
        self.mssv_var.set("")
        self.ho_var.set("")
        self.ten_var.set("")
        self.sonha_var.set("")
        self.tenduong_var.set("")
        self.thanhpho_var.set("")
        self.sdt_var.set("")
        self.mssach_var.set("")
        self.tensach_var.set("")
        self.tacgia_var.set("")
        self.namxb_var.set("")
        self.nhaxb_var.set("")
        self.ngaymuonsach_var.set("")
        self.ngaytrasach_var.set("")
        self.songaymuon_var.set("")
        self.phitramuon_var.set("")
        self.ngayhethan_var.set("")
        self.phimuon_var.set("")
        self.trangthai_var.set("")
        self.txtBox.delete("1.0", END)

        self.txt_Trangthai.config(fg="red")
        self.listbox.config(state=NORMAL)
        self.mstv_var.set(self.generate_mathuvien())
        self.mamuon_var.set(self.generate_mamuon())

    def xoa(self):
        if self.mamuon_var.get() == "":
            messagebox.showerror("Lỗi", "Vui lòng chọn một phiếu mượn ở bảng dưới để Xóa!")
            return
        confirm = messagebox.askyesno("Xác nhận nguy hiểm", "Bạn có thực sự muốn XÓA VĨNH VIỄN phiếu mượn này?")
        if not confirm:
            return
        conn = self.connect_db()
        if not conn: return
        try:
            myCursor = conn.cursor()
            myCursor.execute("DELETE FROM CHI_TIET_MUON WHERE MaPhieuMuon=%s", (self.mamuon_var.get(),))
            myCursor.execute("DELETE FROM PHIEU_MUON WHERE MaPhieuMuon=%s", (self.mamuon_var.get(),))
            conn.commit()
            conn.close()
            self.fetchData()
            self.reset()
            messagebox.showinfo("Thành Công", "Dữ Liệu Đã Được Xóa!")
        except Exception as ex:
            messagebox.showerror("Lỗi CSDL", f"Lỗi khi xóa:\n{ex}")

    def thoat(self):
        thoat = tkinter.messagebox.askyesno("Thoát", "Bạn có muốn đóng hệ thống không?")
        if thoat > 0:
            self.root.destroy()


if __name__ == '__main__':
    root = Tk()
    obj = HeThongQuanLyThuVienClass(root)
    root.mainloop()

