from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from datetime import datetime
from config import get_connection


class PaymentWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Payment Tracking")
        self.root.geometry("1100x550+250+180")

        lbl_title = Label(self.root, text="PAYMENT TRACKING", font=("times new roman", 18, "bold"),
                          bg="black", fg="gold", bd=4, relief=RIDGE)
        lbl_title.pack(fill=X)

        form_frame = LabelFrame(self.root, text="Record Payment", font=("times new roman", 12, "bold"),
                                bd=2, relief=RIDGE, padx=10, pady=10)
        form_frame.place(x=5, y=50, width=400, height=350)

        fields = [("Contact:", "contact"), ("Customer Name:", "name"), ("Amount:", "amount"),
                  ("Description:", "desc")]
        self.vars = {}
        for i, (label, key) in enumerate(fields):
            Label(form_frame, text=label, font=("arial", 11, "bold")).grid(row=i, column=0, sticky=W, pady=5)
            var = StringVar()
            ttk.Entry(form_frame, textvariable=var, font=("arial", 11), width=25).grid(row=i, column=1, padx=10, pady=5)
            self.vars[key] = var

        Label(form_frame, text="Method:", font=("arial", 11, "bold")).grid(row=4, column=0, sticky=W, pady=5)
        self.var_method = StringVar(value="Cash")
        ttk.Combobox(form_frame, textvariable=self.var_method, font=("arial", 11),
                     values=["Cash", "Card", "UPI", "Net Banking"], state="readonly",
                     width=22).grid(row=4, column=1, padx=10, pady=5)

        btn_frame = Frame(form_frame)
        btn_frame.grid(row=5, column=0, columnspan=2, pady=15)

        Button(btn_frame, text="Record", command=self.record_payment, font=("arial", 10, "bold"),
               bg="black", fg="gold", width=8).grid(row=0, column=0, padx=5)
        Button(btn_frame, text="Reset", command=self.reset, font=("arial", 10, "bold"),
               bg="black", fg="gold", width=8).grid(row=0, column=1, padx=5)

        summary_frame = LabelFrame(self.root, text="Summary", font=("times new roman", 12, "bold"),
                                   bd=2, relief=RIDGE, padx=10, pady=10)
        summary_frame.place(x=5, y=410, width=400, height=110)

        self.lbl_total = Label(summary_frame, text="Total Collected: Rs.0.00", font=("arial", 13, "bold"), fg="green")
        self.lbl_total.pack(anchor=W, pady=5)
        self.lbl_pending = Label(summary_frame, text="Pending: 0", font=("arial", 13, "bold"), fg="red")
        self.lbl_pending.pack(anchor=W, pady=5)

        table_frame = LabelFrame(self.root, text="Payment History", font=("times new roman", 12, "bold"),
                                 bd=2, relief=RIDGE)
        table_frame.place(x=415, y=50, width=670, height=470)

        scroll_y = Scrollbar(table_frame, orient=VERTICAL)
        self.tree = ttk.Treeview(table_frame,
                                 columns=("id", "contact", "name", "amount", "method", "date", "desc", "status"),
                                 yscrollcommand=scroll_y.set, height=18)
        scroll_y.config(command=self.tree.yview)

        self.tree.heading("id", text="ID")
        self.tree.heading("contact", text="Contact")
        self.tree.heading("name", text="Name")
        self.tree.heading("amount", text="Amount")
        self.tree.heading("method", text="Method")
        self.tree.heading("date", text="Date")
        self.tree.heading("desc", text="Description")
        self.tree.heading("status", text="Status")

        self.tree["show"] = "headings"
        for col in ("id", "contact", "name", "amount", "method", "date", "desc", "status"):
            self.tree.column(col, width=80)

        scroll_y.pack(side=RIGHT, fill=Y)
        self.tree.pack(fill=BOTH, expand=True)
        self.fetch_data()

    def record_payment(self):
        if self.vars["contact"].get() == "" or self.vars["amount"].get() == "":
            messagebox.showerror("Error", "Contact and Amount are required")
            return
        try:
            float(self.vars["amount"].get())
        except ValueError:
            messagebox.showerror("Error", "Amount must be a number")
            return

        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO payments (contact, customer_name, amount, payment_method, description, status) VALUES (%s,%s,%s,%s,%s,%s)",
                (self.vars["contact"].get(), self.vars["name"].get(), self.vars["amount"].get(),
                 self.var_method.get(), self.vars["desc"].get(), "Paid"))
            conn.commit()
            messagebox.showinfo("Success", "Payment recorded")
            self.fetch_data()
            self.reset()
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
            cursor.execute("SELECT payment_id, contact, customer_name, amount, payment_method, payment_date::date, description, status FROM payments ORDER BY payment_id DESC")
            rows = cursor.fetchall()
            self.tree.delete(*self.tree.get_children())
            for row in rows:
                self.tree.insert("", "end", values=row)

            cursor.execute("SELECT COALESCE(SUM(amount), 0) FROM payments WHERE status='Paid'")
            total = float(cursor.fetchone()[0])
            self.lbl_total.config(text=f"Total Collected: Rs.{total:.2f}")

            cursor.execute("SELECT COUNT(*) FROM payments WHERE status='Pending'")
            pending = cursor.fetchone()[0]
            self.lbl_pending.config(text=f"Pending: {pending}")

        except Exception as e:
            messagebox.showerror("Database Error", f"Error: {e}")
        finally:
            if conn and not conn.closed:
                conn.close()

    def reset(self):
        for var in self.vars.values():
            var.set("")
        self.var_method.set("Cash")
