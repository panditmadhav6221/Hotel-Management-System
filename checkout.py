from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from datetime import datetime
from config import get_connection, PRICING, TAX_RATE


class CheckoutWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Checkout")
        self.root.geometry("1100x550+250+180")

        lbl_title = Label(self.root, text="CHECKOUT", font=("times new roman", 18, "bold"),
                          bg="black", fg="gold", bd=4, relief=RIDGE)
        lbl_title.pack(fill=X)

        search_frame = Frame(self.root, bd=2, relief=RIDGE, padx=10, pady=10)
        search_frame.pack(fill=X, padx=10, pady=5)

        Label(search_frame, text="Contact Number:", font=("arial", 12, "bold")).pack(side=LEFT, padx=5)
        self.var_contact = StringVar()
        ttk.Entry(search_frame, textvariable=self.var_contact, font=("arial", 12), width=20).pack(side=LEFT, padx=5)
        Button(search_frame, text="Fetch Booking", command=self.fetch_booking,
               font=("arial", 11, "bold"), bg="black", fg="gold", width=15).pack(side=LEFT, padx=5)

        info_frame = Frame(self.root, bd=2, relief=RIDGE, padx=10, pady=10)
        info_frame.pack(fill=X, padx=10, pady=5)

        labels = ["Customer Name:", "Room Type:", "Room No:", "Check-in:", "Check-out:", "No of Days:", "Meal:"]
        self.info_labels = {}
        for i, label in enumerate(labels):
            Label(info_frame, text=label, font=("arial", 11, "bold")).grid(row=i // 3, column=(i % 3) * 2, sticky=W, padx=5, pady=3)
            val = Label(info_frame, text="--", font=("arial", 11), fg="blue")
            val.grid(row=i // 3, column=(i % 3) * 2 + 1, sticky=W, padx=5, pady=3)
            self.info_labels[label] = val

        bill_frame = Frame(self.root, bd=2, relief=RIDGE, padx=10, pady=10)
        bill_frame.pack(fill=X, padx=10, pady=5)

        Label(bill_frame, text="Room Charge:", font=("arial", 12, "bold")).grid(row=0, column=0, sticky=W, padx=10)
        self.lbl_room_charge = Label(bill_frame, text="Rs.0.00", font=("arial", 12), fg="blue")
        self.lbl_room_charge.grid(row=0, column=1, sticky=W, padx=10)

        Label(bill_frame, text="Service Charges:", font=("arial", 12, "bold")).grid(row=0, column=2, sticky=W, padx=10)
        self.lbl_service = Label(bill_frame, text="Rs.0.00", font=("arial", 12), fg="blue")
        self.lbl_service.grid(row=0, column=3, sticky=W, padx=10)

        Label(bill_frame, text="Tax (10%):", font=("arial", 12, "bold")).grid(row=1, column=0, sticky=W, padx=10)
        self.lbl_tax = Label(bill_frame, text="Rs.0.00", font=("arial", 12), fg="blue")
        self.lbl_tax.grid(row=1, column=1, sticky=W, padx=10)

        Label(bill_frame, text="TOTAL:", font=("arial", 14, "bold")).grid(row=1, column=2, sticky=W, padx=10)
        self.lbl_total = Label(bill_frame, text="Rs.0.00", font=("arial", 14, "bold"), fg="red")
        self.lbl_total.grid(row=1, column=3, sticky=W, padx=10)

        btn_frame = Frame(self.root, bd=2, relief=RIDGE)
        btn_frame.pack(fill=X, padx=10, pady=10)

        Button(btn_frame, text="Process Checkout", command=self.process_checkout,
               font=("arial", 12, "bold"), bg="green", fg="white", width=20).pack(side=LEFT, padx=10, pady=5)
        Button(btn_frame, text="Print Invoice", command=self.print_invoice,
               font=("arial", 12, "bold"), bg="blue", fg="white", width=15).pack(side=LEFT, padx=10, pady=5)
        Button(btn_frame, text="Reset", command=self.reset,
               font=("arial", 12, "bold"), bg="gray", fg="white", width=10).pack(side=LEFT, padx=10, pady=5)

        self.current_booking = None
        self.service_total = 0.0

    def fetch_booking(self):
        contact = self.var_contact.get().strip()
        if not contact:
            messagebox.showerror("Error", "Please enter contact number")
            return

        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM room WHERE contact=%s", (contact,))
            booking = cursor.fetchone()

            if not booking:
                messagebox.showerror("Error", "No active booking found for this contact")
                return

            self.current_booking = {
                "contact": booking[0], "checkin": booking[1], "checkout": booking[2],
                "roomtype": booking[3], "roomavailable": booking[4], "meal": booking[5],
                "noofdays": booking[6]
            }

            cursor.execute("SELECT Name FROM customer WHERE Mobile=%s", (contact,))
            name_row = cursor.fetchone()
            self.info_labels["Customer Name:"].config(text=name_row[0] if name_row else "N/A")
            self.info_labels["Room Type:"].config(text=booking[3])
            self.info_labels["Room No:"].config(text=booking[4])
            self.info_labels["Check-in:"].config(text=booking[1])
            self.info_labels["Check-out:"].config(text=booking[2])
            self.info_labels["No of Days:"].config(text=booking[6])
            self.info_labels["Meal:"].config(text=booking[5])

            cursor.execute("SELECT COALESCE(SUM(price * quantity), 0) FROM room_service WHERE contact=%s AND status != 'Cancelled'", (contact,))
            self.service_total = float(cursor.fetchone()[0])

            daily_rate = PRICING.get(booking[3], {}).get(booking[5], 0)
            try:
                no_of_days = int(booking[6])
            except (ValueError, TypeError):
                no_of_days = 0
            room_charge = daily_rate * no_of_days
            subtotal = room_charge + self.service_total
            tax = subtotal * TAX_RATE
            grand_total = subtotal + tax

            self.lbl_room_charge.config(text=f"Rs.{room_charge:.2f}")
            self.lbl_service.config(text=f"Rs.{self.service_total:.2f}")
            self.lbl_tax.config(text=f"Rs.{tax:.2f}")
            self.lbl_total.config(text=f"Rs.{grand_total:.2f}")

        except Exception as e:
            messagebox.showerror("Database Error", f"Error: {e}")
        finally:
            if conn and not conn.closed:
                conn.close()

    def process_checkout(self):
        if not self.current_booking:
            messagebox.showerror("Error", "Please fetch a booking first")
            return

        confirm = messagebox.askyesno("Confirm Checkout", "Process checkout for this booking?")
        if not confirm:
            return

        contact = self.current_booking["contact"]
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute("SELECT Name FROM customer WHERE Mobile=%s", (contact,))
            name_row = cursor.fetchone()
            cust_name = name_row[0] if name_row else "N/A"

            cursor.execute(
                "INSERT INTO checkin_log (contact, customer_name, roomno, action) VALUES (%s, %s, %s, %s)",
                (contact, cust_name, self.current_booking["roomavailable"], "Checkout"))

            cursor.execute("DELETE FROM room WHERE contact=%s", (contact,))
            conn.commit()

            messagebox.showinfo("Success", "Checkout processed successfully!")
            self.reset()

        except Exception as e:
            messagebox.showerror("Database Error", f"Error: {e}")
        finally:
            if conn and not conn.closed:
                conn.close()

    def print_invoice(self):
        if not self.current_booking:
            messagebox.showerror("Error", "Please fetch a booking first")
            return

        invoice = f"""
{'='*45}
         HOTEL MANAGEMENT SYSTEM
           CHECKOUT INVOICE
{'='*45}
Contact:      {self.current_booking['contact']}
Room Type:    {self.current_booking['roomtype']}
Room No:      {self.current_booking['roomavailable']}
Check-in:     {self.current_booking['checkin']}
Check-out:    {self.current_booking['checkout']}
No of Days:   {self.current_booking['noofdays']}
Meal:         {self.current_booking['meal']}
{'-'*45}
Room Charge:  {self.lbl_room_charge.cget('text')}
Service:      {self.lbl_service.cget('text')}
Tax (10%):    {self.lbl_tax.cget('text')}
{'-'*45}
TOTAL:        {self.lbl_total.cget('text')}
{'='*45}
        Thank you! Visit again.
{'='*45}
        """

        win = Toplevel(self.root)
        win.title("Invoice")
        win.geometry("450x500")
        txt = Text(win, font=("Courier", 11), padx=10, pady=10)
        txt.pack(fill=BOTH, expand=True)
        txt.insert(END, invoice)
        txt.config(state=DISABLED)

    def reset(self):
        self.var_contact.set("")
        self.current_booking = None
        self.service_total = 0.0
        for lbl in self.info_labels.values():
            lbl.config(text="--")
        self.lbl_room_charge.config(text="Rs.0.00")
        self.lbl_service.config(text="Rs.0.00")
        self.lbl_tax.config(text="Rs.0.00")
        self.lbl_total.config(text="Rs.0.00")
