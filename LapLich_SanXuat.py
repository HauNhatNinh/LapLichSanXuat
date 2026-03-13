import customtkinter as ctk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

# Thiết lập giao diện: Chế độ Sáng (Light Mode)
ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("blue")


def giai_thuat_quy_hoach_dong(a, t, e, x):
    n = len(a[0])
    f1, f2 = [0] * n, [0] * n
    l1, l2 = [0] * n, [0] * n

    f1[0], f2[0] = e[0] + a[0][0], e[1] + a[1][0]

    for j in range(1, n):
        # Dây chuyền 1
        if f1[j - 1] + a[0][j] <= f2[j - 1] + t[1][j] + a[0][j]:
            f1[j], l1[j] = f1[j - 1] + a[0][j], 1
        else:
            f1[j], l1[j] = f2[j - 1] + t[1][j] + a[0][j], 2

        # Dây chuyền 2
        if f2[j - 1] + a[1][j] <= f1[j - 1] + t[0][j] + a[1][j]:
            f2[j], l2[j] = f2[j - 1] + a[1][j], 2
        else:
            f2[j], l2[j] = f1[j - 1] + t[0][j] + a[1][j], 1

    if f1[n - 1] + x[0] <= f2[n - 1] + x[1]:
        tong_phi, dong_cuoi = f1[n - 1] + x[0], 1
    else:
        tong_phi, dong_cuoi = f2[n - 1] + x[1], 2

    duong_di = [0] * n
    curr = dong_cuoi
    duong_di[n - 1] = curr
    for j in range(n - 1, 0, -1):
        curr = l1[j] if curr == 1 else l2[j]
        duong_di[j - 1] = curr
    return tong_phi, duong_di


class UngDungToiUuSanXuat(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Phần mềm Tối ưu hóa Chuỗi Sản xuất")
        self.geometry("1200x750")
        self.configure(fg_color="#FFFFFF")  # Nền trắng chủ đạo

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Cột điều khiển bên trái
        self.sidebar = ctk.CTkFrame(self, width=320, corner_radius=0, fg_color="#F2F2F2")
        self.sidebar.grid(row=0, column=0, sticky="nsew")

        self.tieude = ctk.CTkLabel(self.sidebar, text="THÔNG SỐ SẢN XUẤT",
                                   font=ctk.CTkFont(size=20, weight="bold"), text_color="#333333")
        self.tieude.grid(row=0, column=0, padx=20, pady=(30, 20))

        self.o_nhap = {}
        truong_du_lieu = [
            ("Chi phí Trạm Dây 1", "a1", "7, 9, 3, 4, 8"),
            ("Chi phí Trạm Dây 2", "a2", "8, 5, 6, 4, 5"),
            ("Phí chuyển Dây 1 -> 2", "t1", "0, 2, 3, 1, 3"),
            ("Phí chuyển Dây 2 -> 1", "t2", "0, 2, 1, 2, 2"),
            ("Chi phí Vào (e1, e2)", "e", "2, 4"),
            ("Chi phí Ra (x1, x2)", "x", "3, 2")
        ]

        for i, (nhan, khoa, mac_dinh) in enumerate(truong_du_lieu):
            lbl = ctk.CTkLabel(self.sidebar, text=nhan, text_color="#555555")
            lbl.grid(row=i * 2 + 1, column=0, padx=25, pady=(10, 0), sticky="w")
            entry = ctk.CTkEntry(self.sidebar, width=270, fg_color="white", text_color="black", border_color="#CCCCCC")
            entry.insert(0, mac_dinh)
            entry.grid(row=i * 2 + 2, column=0, padx=25, pady=(2, 10))
            self.o_nhap[khoa] = entry

        self.nut_chay = ctk.CTkButton(self.sidebar, text="BẮT ĐẦU TỐI ƯU", height=45,
                                      command=self.cap_nhat,
                                      font=ctk.CTkFont(size=15, weight="bold"))
        self.nut_chay.grid(row=15, column=0, padx=25, pady=40)

        # Khu vực hiển thị đồ thị
        self.main_frame = ctk.CTkFrame(self, fg_color="white", corner_radius=15)
        self.main_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")

        self.fig = Figure(figsize=(8, 6), dpi=100, facecolor='white')
        self.ax = self.fig.add_subplot(111)

        self.canvas = FigureCanvasTkAgg(self.fig, master=self.main_frame)
        self.canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)

    def cap_nhat(self):
        try:
            a = [[int(i) for i in self.o_nhap["a1"].get().split(",")],
                 [int(i) for i in self.o_nhap["a2"].get().split(",")]]
            t = [[int(i) for i in self.o_nhap["t1"].get().split(",")],
                 [int(i) for i in self.o_nhap["t2"].get().split(",")]]
            e = [int(i) for i in self.o_nhap["e"].get().split(",")]
            x = [int(i) for i in self.o_nhap["x"].get().split(",")]

            phi, duong = giai_thuat_quy_hoach_dong(a, t, e, x)
            self.ve(a, duong, phi)
        except:
            pass

    def ve(self, a, duong, phi):
        self.ax.clear()
        n = len(a[0])
        self.ax.set_facecolor('#F9F9F9')

        for i in range(2):
            y = 2 - i
            self.ax.scatter(range(1, n + 1), [y] * n, s=1500, c='#E0E0E0', edgecolors='#333333', zorder=3)
            for j in range(n):
                self.ax.text(j + 1, y, f"${a[i][j]}", ha='center', va='center', fontweight='bold')

        px, py = list(range(1, n + 1)), [2 if p == 1 else 1 for p in duong]
        self.ax.plot(px, py, color='#FF5252', linewidth=6, alpha=0.8, zorder=2)

        self.ax.set_title(f"KẾT QUẢ TỐI ƯU - TỔNG CHI PHÍ: {phi}", fontsize=16, pad=20, fontweight='bold')
        self.ax.set_yticks([1, 2])
        self.ax.set_yticklabels(["Dây chuyền 2", "Dây chuyền 1"])
        self.ax.set_xticks(range(1, n + 1))
        self.ax.set_xticklabels([f"Trạm {i}" for i in range(1, n + 1)])
        for s in self.ax.spines.values(): s.set_visible(False)
        self.canvas.draw()


if __name__ == "__main__":
    app = UngDungToiUuSanXuat()
    app.mainloop()