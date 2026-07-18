from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from datetime import datetime
from config import get_connection


class RoomServiceWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Room Service")
        self.root.geometry("1100x550+250+180")

        lbl_title = Label(self.root, text="ROOM SERVICE ORDERS", font=("times new roman", 18, "bold"),
                          bg="black", fg="gold", bd=4, relief=RIDGE)
        lbl_title.pack(fill=X)

        form_frame = LabelFrame(self.root, text="New Order", font=("times new roman", 12, "bold"),
                                bd=2, relief=RIDGE, padx=10, pady=10)
        form_frame.place(x=5, y=50, width=400, height=350)

        fields = [("Contact:", "contact"), ("Room No:", "roomno"), ("Item:", "item"), ("Qty:", "qty"), ("Price:", "price")]
        self.vars = {}
        for i, (label, key) in enumerate(fields):
            Label(form_frame, text=label, font=("arial", 11, "bold")).grid(row=i, column=0, sticky=W, pady=5)
            var = StringVar()
            ttk.Entry(form_frame, textvariable=var, font=("arial", 11), width=25).grid(row=i, column=1, padx=10, pady=5)
            self.vars[key] = var

        Label(form_frame, text="Status:", font=("arial", 11, "bold")).grid(row=5, column=0, sticky=W, pady=5)
        self.var_status = StringVar(value="Pending")
        ttk.Combobox(form_frame, textvariable=self.var_status, font=("arial", 11),
                     values=["Pending", "Preparing", "Delivered", "Cancelled"], state="readonly",
                     width=22).grid(row=5, column=1, padx=10, pady=5)

        btn_frame = Frame(form_frame)
        btn_frame.grid(row=6, column=0, columnspan=2, pady=15)
        Button(btn_frame, text="Place Order", command=self.place_order, font=("arial", 10, "bold"),
               bg="black", fg="gold", width=10).grid(row=0, column=0, padx=5)
        Button(btn_frame, text="Update Status", command=self.update_status, font=("arial", 10, "bold"),
               bg="black", fg="gold", width=12).grid(row=0, column=1, padx=5)
        Button(btn_frame, text="Reset", command=self.reset, font=("arial", 10, "bold"),
               bg="black", fg="gold", width=8).grid(row=0, column=2, padx=5)

        table_frame = LabelFrame(self.root, text="Orders", font=("times new roman", 12, "bold"),
                                 bd=2, relief=RIDGE)
        table_frame.place(x=415, y=50, width=670, height=470)

        scroll_y = Scrollbar(table_frame, orient=VERTICAL)
        self.tree = ttk.Treeview(table_frame,
                                 columns=("id", "contact", "roomno", "item", "qty", "price", "time", "status"),
                                 yscrollcommand=scroll_y.set, height=18)
        scroll_y.config(command=self.tree.yview)

        self.tree.heading("id", text="ID")
        self.tree.heading("contact", text="Contact")
        self.tree.heading("roomno", text="Room")
        self.tree.heading("item", text="Item")
        self.tree.heading("qty", text="Qty")
        self.tree.heading("price", text="Price")
        self.tree.heading("time", text="Time")
        self.tree.heading("status", text="Status")

        self.tree["show"] = "headings"
        for col in ("id", "contact", "roomno", "item", "qty", "price", "time", "status"):
            self.tree.column(col, width=80)

        scroll_y.pack(side=RIGHT, fill=Y)
        self.tree.pack(fill=BOTH, expand=True)
        self.tree.bind("<ButtonRelease-1>", self.get_cursor)
        self.fetch_data()

    def place_order(self):
        if self.vars["contact"].get() == "" or self.vars["item"].get() == "":
            messagebox.showerror("Error", "Contact and Item are required")
            return
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO room_service (contact, roomno, item_name, quantity, price, status) VALUES (%s,%s,%s,%s,%s,%s)",
                (self.vars["contact"].get(), self.vars["roomno"].get(), self.vars["item"].get(),
                 self.vars["qty"].get() or "1", self.vars["price"].get() or "0", self.var_status.get()))
            conn.commit()
            messagebox.showinfo("Success", "Order placed")
            self.fetch_data()
            self.reset()
        except Exception as e:
            messagebox.showerror("Database Error", f"Error: {e}")
        finally:
            if conn and not conn.closed:
                conn.close()

    def update_status(self):
        if not hasattr(self, 'selected_id'):
            messagebox.showerror("Error", "Select an order")
            return
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("UPDATE room_service SET status=%s WHERE order_id=%s",
                           (self.var_status.get(), self.selected_id))
            conn.commit()
            messagebox.showinfo("Success", "Status updated")
            self.fetch_data()
        except Exception as e:
            messagebox.showerror("Database Error", f"Error: {e}")
        finally:
            if conn and not conn.closed:
                conn.close()

    def fetch_data(self):
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT order_id, contact, roomno, item_name, quantity, price, order_time::timestamp(0), status FROM room_service ORDER BY order_id DESC")
            rows = cursor.fetchall()
            self.tree.delete(*self.tree.get_children())
            for row in rows:
                self.tree.insert("", "end", values=row)
        except Exception as e:
            messagebox.showerror("Database Error", f"Error: {e}")
        finally:
            if conn and not conn.closed:
                conn.close()

    def get_cursor(self, event=""):
        try:
            row_id = self.tree.focus()
            if not row_id:
                return
            content = self.tree.item(row_id)
            row = content.get("values", [])
            if not row:
                return
            self.selected_id = row[0]
            self.vars["contact"].set(row[1])
            self.vars["roomno"].set(row[2])
            self.vars["item"].set(row[3])
            self.vars["qty"].set(row[4])
            self.vars["price"].set(row[5])
            self.var_status.set(row[7])
        except Exception as e:
            messagebox.showerror("Error", f"Error: {e}")

    def reset(self):
        for var in self.vars.values():
            var.set("")
        self.var_status.set("Pending")
        if hasattr(self, 'selected_id'):
            del self.selected_id
