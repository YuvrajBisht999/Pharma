from tkinter import *
from tkinter import ttk

class PharmacyManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Pharmacy Management System")
        self.root.geometry("1550x800+0+0")
        self.root.config(bg="#f0f2f5")

        # ================= Title =================
        lbl_title = Label(
            self.root,
            text="PHARMACY MANAGEMENT SYSTEM",
            bd=10,
            relief=RIDGE,
            bg="#0d47a1",
            fg="white",
            font=("Arial", 24, "bold"),
            pady=10
        )
        lbl_title.pack(side=TOP, fill=X)

        # ================= Main Frames =================
        data_frame = Frame(self.root, bd=5, relief=RIDGE, bg="#f0f2f5")
        data_frame.place(x=10, y=80, width=1530, height=400)

        data_frame_left = LabelFrame(
            data_frame,
            bd=2,
            relief=RIDGE,
            padx=10,
            bg="white",
            fg="#0d47a1",
            font=("Arial", 12, "bold"),
            text="Medicine Information"
        )
        data_frame_left.place(x=0, y=5, width=900, height=350)

        data_frame_right = LabelFrame(
            data_frame,
            bd=2,
            relief=RIDGE,
            padx=10,
            bg="white",
            fg="#0d47a1",
            font=("Arial", 12, "bold"),
            text="Medicine Add Department"
        )
        data_frame_right.place(x=910, y=5, width=540, height=350)

        # ================= Button Frame =================
        button_frame = Frame(self.root, bd=5, relief=RIDGE, padx=10, bg="#f0f2f5")
        button_frame.place(x=10, y=500, width=1530, height=65)

        btns = [
            ("Medicine Add", "#1976d2"),
            ("UPDATE", "#0288d1"),
            ("DELETE", "#d32f2f"),
            ("RESET", "#757575"),
            ("EXIT", "#616161")
        ]

        for i, (text, color) in enumerate(btns):
            Button(
                button_frame,
                text=text,
                bg=color,
                fg="white",
                font=("Arial", 12, "bold"),
                width=14
            ).grid(row=0, column=i, padx=5)

        # Search Section
        Label(button_frame, text="Search By", bg="#f0f2f5", fg="#212121",
              font=("Arial", 12, "bold")).grid(row=0, column=5, sticky=W, padx=10)

        search_combo = ttk.Combobox(button_frame, width=16,
                                    font=("Arial", 12, "bold"), state="readonly")
        search_combo["values"] = ("Ref", "Medicine Name", "Lot")
        search_combo.current(0)
        search_combo.grid(row=0, column=6, padx=5)

        txt_search = Entry(button_frame, bd=3, relief=RIDGE,
                           width=12, font=("Arial", 12, "bold"))
        txt_search.grid(row=0, column=7, padx=5)

        Button(button_frame, text="SEARCH", font=("Arial", 12, "bold"),
               width=14, bg="#1976d2", fg="white").grid(row=0, column=8, padx=5)
        Button(button_frame, text="SHOW ALL", font=("Arial", 12, "bold"),
               width=13, bg="#0288d1", fg="white").grid(row=0, column=9, padx=5)

        # ================= Left Frame Fields =================
        Label(data_frame_left, text="Reference No:", font=("Arial", 12, "bold"), bg="white").grid(row=0, column=0, sticky=W, pady=5)
        ref_combo = ttk.Combobox(data_frame_left, width=27, font=("Arial", 12, "bold"), state="readonly")
        ref_combo["values"] = ("Ref", "Medicine Name", "Lot")
        ref_combo.current(0)
        ref_combo.grid(row=0, column=1, pady=5)

        Label(data_frame_left, text="Company Name:", font=("Arial", 12, "bold"), bg="white").grid(row=1, column=0, sticky=W, pady=5)
        Entry(data_frame_left, bd=2, relief=RIDGE, width=29, font=("Arial", 12)).grid(row=1, column=1, pady=5)

        Label(data_frame_left, text="Type Of Medicine:", font=("Arial", 12, "bold"), bg="white").grid(row=2, column=0, sticky=W, pady=5)
        com_type = ttk.Combobox(data_frame_left, width=27, font=("Arial", 12, "bold"), state="readonly")
        com_type['values'] = ("Tablet", "Liquid", "Capsule", "Syrup", "Inhaler", "Injection")
        com_type.grid(row=2, column=1, pady=5)

        Label(data_frame_left, text="Medicine Name:", font=("Arial", 12, "bold"), bg="white").grid(row=3, column=0, sticky=W, pady=5)
        com_med_name = ttk.Combobox(data_frame_left, width=27, font=("Arial", 12, "bold"), state="readonly")
        com_med_name['values'] = ("Nice", "Novel")
        com_med_name.current(0)
        com_med_name.grid(row=3, column=1, pady=5)

        fields = ["Lot No", "Issue Date", "Exp Date"]
        for i, field in enumerate(fields, start=4):
            Label(data_frame_left, text=f"{field}:", font=("Arial", 12, "bold"), bg="white").grid(row=i, column=0, sticky=W, pady=5)
            Entry(data_frame_left, bd=2, relief=RIDGE, width=29, font=("Arial", 12)).grid(row=i, column=1, pady=5)

        # ================= Right Frame =================
        Label(data_frame_right, text="Reference No:", font=('Arial', 12, 'bold'), bg="white").place(x=10, y=20)
        Entry(data_frame_right, font=('Arial', 12, 'bold'), bg="white", bd=2, relief=RIDGE, width=20).place(x=150, y=20)

        Label(data_frame_right, text="Medicine Name:", font=('Arial', 12, 'bold'), bg="white").place(x=10, y=60)
        Entry(data_frame_right, font=('Arial', 12, 'bold'), bg="white", bd=2, relief=RIDGE, width=20).place(x=150, y=60)

        # Table for medicines
        side_frame = Frame(data_frame_right, bd=2, relief=RIDGE, bg="white")
        side_frame.place(x=10, y=100, width=300, height=200)

        sc_x = ttk.Scrollbar(side_frame, orient=HORIZONTAL)
        sc_y = ttk.Scrollbar(side_frame, orient=VERTICAL)
        self.medicine_table = ttk.Treeview(
            side_frame,
            columns=("ref", "medname"),
            xscrollcommand=sc_x.set,
            yscrollcommand=sc_y.set,
            height=8
        )
        sc_x.pack(side=BOTTOM, fill=X)
        sc_y.pack(side=RIGHT, fill=Y)
        sc_x.config(command=self.medicine_table.xview)
        sc_y.config(command=self.medicine_table.yview)

        self.medicine_table.heading("ref", text="Reference No")
        self.medicine_table.heading("medname", text="Medicine Name")
        self.medicine_table["show"] = "headings"
        self.medicine_table.column("ref", width=120)
        self.medicine_table.column("medname", width=150)
        self.medicine_table.pack(fill=BOTH, expand=1)

        # Buttons under right frame
        down_frame = Frame(data_frame_right, bd=2, relief=RIDGE, bg="#f0f2f5")
        down_frame.place(x=330, y=100, width=180, height=200)
        btn_names = [("ADD", "#1976d2"), ("UPDATE", "#0288d1"), ("DELETE", "#d32f2f"), ("CLEAR", "#757575")]
        for i, (name, color) in enumerate(btn_names):
            Button(down_frame, text=name, font=('Arial', 12, 'bold'),
                   width=15, bg=color, fg="white", pady=5).grid(row=i, column=0, pady=5)

        # ================= Table Frame =================
        table_frame = Frame(self.root, bd=5, relief=RIDGE, padx=10, bg="#f0f2f5")
        table_frame.place(x=10, y=600, width=1500, height=180)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.pharmacy_table = ttk.Treeview(
            table_frame,
            columns=("reg", "companyname", "type", "tabletname", "lotno", "issuedate", "expdate"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set,
            height=7
        )

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.pharmacy_table.xview)
        scroll_y.config(command=self.pharmacy_table.yview)

        headings = [
            ("reg", "Reference No"),
            ("companyname", "Company Name"),
            ("type", "Type of Medicine"),
            ("tabletname", "Tablet Name"),
            ("lotno", "Lot No"),
            ("issuedate", "Issue Date"),
            ("expdate", "Exp Date")
        ]

        for col, title in headings:
            self.pharmacy_table.heading(col, text=title)
            self.pharmacy_table.column(col, width=150)

        self.pharmacy_table["show"] = "headings"
        self.pharmacy_table.pack(fill=BOTH, expand=1)

        # ================= Style Treeview =================
        style = ttk.Style()
        style.theme_use("default")
        style.configure("Treeview.Heading", font=("Arial", 12, "bold"), background="#1976d2", foreground="white")
        style.configure("Treeview", font=("Arial", 11), rowheight=25)

if __name__ == "__main__":
    root = Tk()
    app = PharmacyManagementSystem(root)
    root.mainloop()