from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from config import get_connection
import urllib.request
import urllib.parse
import json


class NotificationWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Notifications")
        self.root.geometry("900x500+300+150")

        lbl_title = Label(self.root, text="NOTIFICATIONS", font=("times new roman", 18, "bold"),
                          bg="black", fg="gold", bd=4, relief=RIDGE)
        lbl_title.pack(fill=X)

        form_frame = LabelFrame(self.root, text="Send Notification", font=("times new roman", 12, "bold"),
                                bd=2, relief=RIDGE, padx=10, pady=10)
        form_frame.place(x=5, y=50, width=380, height=250)

        Label(form_frame, text="Contact:", font=("arial", 11, "bold")).grid(row=0, column=0, sticky=W, pady=5)
        self.var_contact = StringVar()
        ttk.Entry(form_frame, textvariable=self.var_contact, font=("arial", 11), width=22).grid(row=0, column=1, padx=10, pady=5)

        Label(form_frame, text="Channel:", font=("arial", 11, "bold")).grid(row=1, column=0, sticky=W, pady=5)
        self.var_channel = StringVar(value="Email")
        ttk.Combobox(form_frame, textvariable=self.var_channel, font=("arial", 11),
                     values=["Email", "SMS", "In-App"], state="readonly", width=19).grid(row=1, column=1, padx=10, pady=5)

        Label(form_frame, text="Message:", font=("arial", 11, "bold")).grid(row=2, column=0, sticky=W, pady=5)
        self.txt_msg = Text(form_frame, font=("arial", 11), width=28, height=4)
        self.txt_msg.grid(row=2, column=1, padx=10, pady=5)

        Button(form_frame, text="Send", command=self.send_notification, font=("arial", 10, "bold"),
               bg="black", fg="gold", width=15).grid(row=3, column=0, columnspan=2, pady=10)

        quick_frame = LabelFrame(self.root, text="Quick Notifications", font=("times new roman", 12, "bold"),
                                 bd=2, relief=RIDGE, padx=10, pady=10)
        quick_frame.place(x=5, y=310, width=380, height=200)

        Button(quick_frame, text="Booking Confirmed", command=lambda: self.quick_send("Your booking has been confirmed. Thank you!"),
               font=("arial", 10), bg="#4CAF50", fg="white", width=25).pack(pady=3)
        Button(quick_frame, text="Check-in Reminder", command=lambda: self.quick_send("Reminder: Check-in is today. Welcome!"),
               font=("arial", 10), bg="#2196F3", fg="white", width=25).pack(pady=3)
        Button(quick_frame, text="Check-out Reminder", command=lambda: self.quick_send("Reminder: Check-out is today. Please settle your bill."),
               font=("arial", 10), bg="#FF9800", fg="white", width=25).pack(pady=3)
        Button(quick_frame, text="Payment Due", command=lambda: self.quick_send("Payment is pending. Please settle at the front desk."),
               font=("arial", 10), bg="#F44336", fg="white", width=25).pack(pady=3)

        table_frame = Frame(self.root, bd=2, relief=RIDGE)
        table_frame.place(x=395, y=50, width=490, height=460)

        scroll_y = Scrollbar(table_frame, orient=VERTICAL)
        self.tree = ttk.Treeview(table_frame, columns=("id", "contact", "msg", "channel", "time", "status"),
                                 yscrollcommand=scroll_y.set, height=18)
        scroll_y.config(command=self.tree.yview)

        self.tree.heading("id", text="ID")
        self.tree.heading("contact", text="Contact")
        self.tree.heading("msg", text="Message")
        self.tree.heading("channel", text="Channel")
        self.tree.heading("time", text="Time")
        self.tree.heading("status", text="Status")

        self.tree["show"] = "headings"
        for col in ("id", "contact", "msg", "channel", "time", "status"):
            self.tree.column(col, width=80)

        scroll_y.pack(side=RIGHT, fill=Y)
        self.tree.pack(fill=BOTH, expand=True)
        self.fetch_data()

    def send_notification(self):
        contact = self.var_contact.get().strip()
        message = self.txt_msg.get("1.0", END).strip()
        channel = self.var_channel.get()

        if not contact or not message:
            messagebox.showerror("Error", "Contact and Message are required")
            return

        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO notifications (contact, message, channel, status) VALUES (%s,%s,%s,%s)",
                (contact, message, channel, "Sent"))
            conn.commit()
            messagebox.showinfo("Success", f"Notification sent via {channel}")
            self.txt_msg.delete("1.0", END)
            self.fetch_data()
        except Exception as e:
            messagebox.showerror("Database Error", f"Error: {e}")
        finally:
            if conn and not conn.closed:
                conn.close()

    def quick_send(self, message):
        contact = self.var_contact.get().strip()
        if not contact:
            messagebox.showerror("Error", "Enter contact number first")
            return
        self.txt_msg.delete("1.0", END)
        self.txt_msg.insert(END, message)
        self.send_notification()

    def fetch_data(self):
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT notification_id, contact, message, channel, sent_at::timestamp(0), status FROM notifications ORDER BY notification_id DESC LIMIT 50")
            rows = cursor.fetchall()
            self.tree.delete(*self.tree.get_children())
            for row in rows:
                msg_short = row[2][:30] + "..." if len(str(row[2])) > 30 else row[2]
                self.tree.insert("", "end", values=(row[0], row[1], msg_short, row[3], row[4], row[5]))
        except Exception as e:
            messagebox.showerror("Database Error", f"Error: {e}")
        finally:
            if conn and not conn.closed:
                conn.close()
