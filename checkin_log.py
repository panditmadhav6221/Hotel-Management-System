from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from config import get_connection


class CheckinLogWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Check-in/Check-out Log")
        self.root.geometry("900x500+300+150")

        lbl_title = Label(self.root, text="CHECK-IN / CHECK-OUT LOG", font=("times new roman", 18, "bold"),
                          bg="black", fg="gold", bd=4, relief=RIDGE)
        lbl_title.pack(fill=X)

        filter_frame = Frame(self.root, bd=2, relief=RIDGE, padx=10, pady=10)
        filter_frame.pack(fill=X, padx=10, pady=5)

        Label(filter_frame, text="Filter:", font=("arial", 12, "bold")).pack(side=LEFT, padx=5)
        self.filter_var = StringVar(value="All")
        ttk.Combobox(filter_frame, textvariable=self.filter_var, font=("arial", 11),
                     values=["All", "Check-in", "Checkout"], state="readonly",
                     width=15).pack(side=LEFT, padx=5)
        Button(filter_frame, text="Apply", command=self.fetch_data, font=("arial", 10, "bold"),
               bg="black", fg="gold").pack(side=LEFT, padx=5)
        Button(filter_frame, text="Refresh", command=self.fetch_data, font=("arial", 10, "bold"),
               bg="blue", fg="white").pack(side=LEFT, padx=5)

        table_frame = Frame(self.root, bd=2, relief=RIDGE)
        table_frame.pack(fill=BOTH, expand=True, padx=10, pady=5)

        scroll_y = Scrollbar(table_frame, orient=VERTICAL)
        self.tree = ttk.Treeview(table_frame,
                                 columns=("id", "contact", "name", "room", "action", "time"),
                                 yscrollcommand=scroll_y.set)
        scroll_y.config(command=self.tree.yview)

        self.tree.heading("id", text="ID")
        self.tree.heading("contact", text="Contact")
        self.tree.heading("name", text="Customer")
        self.tree.heading("room", text="Room")
        self.tree.heading("action", text="Action")
        self.tree.heading("time", text="Timestamp")

        self.tree["show"] = "headings"
        for col in ("id", "contact", "name", "room", "action", "time"):
            self.tree.column(col, width=140)

        scroll_y.pack(side=RIGHT, fill=Y)
        self.tree.pack(fill=BOTH, expand=True)
        self.fetch_data()

    def fetch_data(self):
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            filter_val = self.filter_var.get()
            if filter_val == "All":
                cursor.execute("SELECT log_id, contact, customer_name, roomno, action, action_time::timestamp(0) FROM checkin_log ORDER BY log_id DESC")
            else:
                cursor.execute("SELECT log_id, contact, customer_name, roomno, action, action_time::timestamp(0) FROM checkin_log WHERE action=%s ORDER BY log_id DESC", (filter_val,))
            rows = cursor.fetchall()
            self.tree.delete(*self.tree.get_children())
            for row in rows:
                self.tree.insert("", "end", values=row)
        except Exception as e:
            messagebox.showerror("Database Error", f"Error: {e}")
        finally:
            if conn and not conn.closed:
                conn.close()
