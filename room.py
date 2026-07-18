from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk
import random
from datetime import datetime
from tkinter import messagebox
import os
from config import get_connection, IMAGE_BASE, PRICING, TAX_RATE


class roombooking:
    def __init__(self, root):
        self.root = root
        self.root.title("Hotel Management System")
        self.root.geometry("1295x550+230+220")

        self.var__ref = StringVar()
        x = random.randint(1000, 9999)
        self.var__ref.set(str(x))

        self.var_roomno = StringVar()
        self.var_roomtype = StringVar()
        self.var_contact = StringVar()
        self.var_checkin = StringVar()
        self.var_checkout = StringVar()
        self.var_roomavailable = StringVar()
        self.var_meal = StringVar()
        self.var_noofdays = StringVar()
        self.var_paidtax = StringVar()
        self.var_actualtotal = StringVar()
        self.var_total = StringVar()

        lbl_title = Label(self.root, text="ROOM BOOKING DETAILS", font=("times new roman", 18, "bold"),
                          bg="black", fg="gold", bd=4, relief=RIDGE)
        lbl_title.place(x=0, y=0, width=1295, height=50)

        logo_path = os.path.join(IMAGE_BASE, "logohotel.png")
        img2 = Image.open(logo_path)
        img2 = img2.resize((100, 40), Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)
        lblimg = Label(self.root, image=self.photoimg2, bd=0, relief=RIDGE)
        lblimg.place(x=5, y=2, width=100, height=40)

        bed_path = os.path.join(IMAGE_BASE, "bed.jpg")
        img3 = Image.open(bed_path)
        img3 = img3.resize((520, 200), Image.Resampling.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)
        lblimg = Label(self.root, image=self.photoimg3, bd=0, relief=RIDGE)
        lblimg.place(x=760, y=55, width=520, height=200)

        labelframeleft = LabelFrame(self.root, bd=2, relief=RIDGE, text="Roombooking details",
                                    font=("times new roman", 12, "bold"), padx=2)
        labelframeleft.place(x=5, y=50, width=425, height=490)

        lbl_cust_contact = Label(labelframeleft, text="Customer contact :", font=("arial", 13, "bold"), padx=2, pady=6)
        lbl_cust_contact.grid(row=0, column=0, sticky=W)
        enty_contact = ttk.Entry(labelframeleft, font=("arial", 13, "bold"), textvariable=self.var_contact, width=20)
        enty_contact.grid(row=0, column=1, sticky=W)

        btnfeatchdata = Button(labelframeleft, text="Fetch Data", command=self.fetch_contact,
                               font=("arial", 8, "bold"), bg="black", fg="gold", width=8)
        btnfeatchdata.place(x=347, y=4)

        check_in_date = Label(labelframeleft, font=("arial", 12, "bold"), text="Check_in Date:", padx=2, pady=6)
        check_in_date.grid(row=1, column=0, sticky=W)
        checkin_frame = Frame(labelframeleft)
        checkin_frame.grid(row=1, column=1, sticky=W)
        ttk.Entry(checkin_frame, textvariable=self.var_checkin, font=("arial", 13, "bold"), width=20).pack(side=LEFT)
        Button(checkin_frame, text="📅", command=lambda: self.open_calendar(self.var_checkin),
               font=("arial", 10), bg="gold", cursor="hand2").pack(side=LEFT, padx=2)

        lbl_check_out = Label(labelframeleft, font=("arial", 12, "bold"), text="Check_out Date", padx=2, pady=6)
        lbl_check_out.grid(row=2, column=0, sticky=W)
        checkout_frame = Frame(labelframeleft)
        checkout_frame.grid(row=2, column=1, sticky=W)
        ttk.Entry(checkout_frame, textvariable=self.var_checkout, font=("arial", 13, "bold"), width=20).pack(side=LEFT)
        Button(checkout_frame, text="📅", command=lambda: self.open_calendar(self.var_checkout),
               font=("arial", 10), bg="gold", cursor="hand2").pack(side=LEFT, padx=2)

        label_RoomType = Label(labelframeleft, font=("arial", 12, "bold"), text="Room Type:", padx=2, pady=6)
        label_RoomType.grid(row=3, column=0, sticky=W)

        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT roomtype FROM details")
            ide = cursor.fetchall()
        except Exception:
            ide = []
        finally:
            if conn and not conn.closed:
                conn.close()

        combo_RoomType = ttk.Combobox(labelframeleft, font=("arial", 12, "bold"), textvariable=self.var_roomtype, width=27, state="read only")
        combo_RoomType["value"] = ide
        if ide:
            combo_RoomType.current(0)
        combo_RoomType.grid(row=3, column=1, sticky=W)

        lblRoomavailabe = Label(labelframeleft, font=("arial", 12, "bold"), text="Available Room:", padx=2, pady=6)
        lblRoomavailabe.grid(row=4, column=0, sticky=W)

        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT roomno FROM details")
            rows = cursor.fetchall()
        except Exception:
            rows = []
        finally:
            if conn and not conn.closed:
                conn.close()

        combo_RoomNo = ttk.Combobox(labelframeleft, font=("arial", 12, "bold"), textvariable=self.var_roomavailable, width=27, state="read only")
        combo_RoomNo["value"] = rows
        if rows:
            combo_RoomNo.current(0)
        combo_RoomNo.grid(row=4, column=1, sticky=W)

        lblMeal = Label(labelframeleft, font=("arial", 12, "bold"), text="Meal:", padx=2, pady=6)
        lblMeal.grid(row=5, column=0, sticky=W)
        txtMeal = ttk.Combobox(labelframeleft, font=("arial", 12, "bold"), textvariable=self.var_meal, width=27, state="read only")
        txtMeal["value"] = ("Breakfast", "Lunch", "Dinner")
        if txtMeal["value"]:
            txtMeal.current(0)
        txtMeal.grid(row=5, column=1, sticky=W)

        lblNoOfDays = Label(labelframeleft, font=("arial", 12, "bold"), text="No Of Days:", padx=2, pady=6)
        lblNoOfDays.grid(row=6, column=0, sticky=W)
        txtNoOfDays = ttk.Entry(labelframeleft, font=("arial", 13, "bold"), textvariable=self.var_noofdays, width=29)
        txtNoOfDays.grid(row=6, column=1, sticky=W)

        lblPaidTax = Label(labelframeleft, font=("arial", 12, "bold"), text="Paid Tax:", padx=2, pady=6)
        lblPaidTax.grid(row=7, column=0, sticky=W)
        txtPaidTax = ttk.Entry(labelframeleft, font=("arial", 13, "bold"), textvariable=self.var_paidtax, width=29, state="readonly")
        txtPaidTax.grid(row=7, column=1, sticky=W)

        lblSubTotal = Label(labelframeleft, font=("arial", 12, "bold"), text="Sub Total:", padx=2, pady=6)
        lblSubTotal.grid(row=8, column=0, sticky=W)
        txtSubTotal = ttk.Entry(labelframeleft, font=("arial", 13, "bold"), textvariable=self.var_actualtotal, width=29, state="readonly")
        txtSubTotal.grid(row=8, column=1, sticky=W)

        lblIdNumber = Label(labelframeleft, font=("arial", 12, "bold"), text="Total Cost:", padx=2, pady=6)
        lblIdNumber.grid(row=9, column=0, sticky=W)
        txtIdNmber = ttk.Entry(labelframeleft, font=("arial", 13, "bold"), textvariable=self.var_total, width=29, state="readonly")
        txtIdNmber.grid(row=9, column=1, sticky=W)

        btn_Add = Button(labelframeleft, text="Bill", command=self.Total, font=("arial", 12, "bold"), bg="black", fg="gold", width=10)
        btn_Add.grid(row=10, column=0, padx=1, sticky=W)

        btn__frame = Frame(labelframeleft, bd=2, relief=RIDGE)
        btn__frame.place(x=0, y=400, width=412, height=40)

        btn_Add = Button(btn__frame, text="Add", command=self.add__data, font=("arial", 12, "bold"), bg="black", fg="gold", width=9)
        btn_Add.grid(row=0, column=0, padx=1)

        btnUpdate = Button(btn__frame, text="Update", command=self.update, font=("arial", 12, "bold"), bg="black", fg="gold", width=9)
        btnUpdate.grid(row=0, column=1, padx=1)

        btnDelete = Button(btn__frame, text="Delete", command=self.Delete, font=("arial", 12, "bold"), bg="black", fg="gold", width=9)
        btnDelete.grid(row=0, column=2, padx=1)

        btnReset = Button(btn__frame, text="Reset", command=self.reset, font=("arial", 12, "bold"), bg="black", fg="gold", width=9)
        btnReset.grid(row=0, column=3, padx=1)

        img3 = Image.open(bed_path)
        img3 = img3.resize((520, 200), Image.Resampling.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)
        lblimg = Label(self.root, image=self.photoimg3, bd=0, relief=RIDGE)
        lblimg.place(x=760, y=55, width=520, height=200)

        Table__frame = LabelFrame(self.root, bd=2, relief=RIDGE, text="VIEW DETAILS AND SEARCH SYSTEM",
                                  font=("times new roman", 12, "bold"), padx=2)
        Table__frame.place(x=435, y=280, width=860, height=260)

        lblSearchBy = Label(Table__frame, font=("arial", 12, "bold"), text="SEARCH BY:", bg="red", fg="white")
        lblSearchBy.grid(row=0, column=0, sticky=W, padx=2)

        self.search_var = StringVar()
        combo_Search = ttk.Combobox(Table__frame, textvariable=self.search_var, font=("arial", 12, "bold"), width=24, state="readonly")
        combo_Search["value"] = ("Contact", "Room")
        combo_Search.current(0)
        combo_Search.grid(row=0, column=1, padx=2)

        self.txt_search = StringVar()
        txtSearch = ttk.Entry(Table__frame, textvariable=self.txt_search, font=("arial", 13, "bold"), width=24)
        txtSearch.grid(row=0, column=2, padx=2)

        btnSearch = Button(Table__frame, text="Search", command=self.search, font=("arial", 11, "bold"), bg="blue", fg="white", width=10)
        btnSearch.grid(row=0, column=3, padx=1)

        btnShowAll = Button(Table__frame, text="Show All", command=self.fetch_data, font=("arial", 11, "bold"), bg="blue", fg="White", width=10)
        btnShowAll.grid(row=0, column=4, padx=1)

        details_table = Frame(Table__frame, bd=2, relief=RIDGE)
        details_table.place(x=0, y=50, width=860, height=180)

        scroll_x = ttk.Scrollbar(details_table, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(details_table, orient=VERTICAL)

        self.room_Table = ttk.Treeview(details_table,
                                       column=("contact", "checkin", "checkout", "roomtype", "roomavailable", "meal", "noofdays"),
                                       xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.room_Table.xview)
        scroll_y.config(command=self.room_Table.yview)

        self.room_Table.heading("contact", text="Contact")
        self.room_Table.heading("checkin", text="Check-in")
        self.room_Table.heading("checkout", text="Check-out")
        self.room_Table.heading("roomtype", text="Room Type")
        self.room_Table.heading("roomavailable", text="Room Available")
        self.room_Table.heading("meal", text="Meal")
        self.room_Table.heading("noofdays", text="No-Of-Days")

        self.room_Table["show"] = "headings"

        for col in ("contact", "checkin", "checkout", "roomtype", "roomavailable", "meal", "noofdays"):
            self.room_Table.column(col, width=100)

        self.room_Table.pack(fill=BOTH, expand=1)
        self.room_Table.bind("<ButtonRelease-1>", self.get_cursor)
        self.fetch_data()

    def add__data(self):
        if self.var_contact.get() == "" or self.var_checkin.get() == "":
            messagebox.showerror("Error", "All fields are required")
            return
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                """INSERT INTO room (roomtype, contact, checkin, checkout, roomavailable, meal, noofdays)
                   VALUES (%s, %s, %s, %s, %s, %s, %s)""",
                (
                    self.var_roomtype.get(), self.var_contact.get(), self.var_checkin.get(),
                    self.var_checkout.get(), self.var_roomavailable.get(),
                    self.var_meal.get(), self.var_noofdays.get()))

            cursor.execute("SELECT Name FROM customer WHERE Mobile=%s", (self.var_contact.get(),))
            name_row = cursor.fetchone()
            cust_name = name_row[0] if name_row else "N/A"
            cursor.execute(
                "INSERT INTO checkin_log (contact, customer_name, roomno, action) VALUES (%s, %s, %s, %s)",
                (self.var_contact.get(), cust_name, self.var_roomavailable.get(), "Check-in"))
            conn.commit()
            self.fetch_data()
            messagebox.showinfo("Success", "Room Booked", parent=self.root)
        except Exception as e:
            messagebox.showerror("Database Error", f"Error due to: {str(e)}", parent=self.root)
        finally:
            if conn and not conn.closed:
                conn.close()

    def fetch_data(self):
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM room")
            rows = cursor.fetchall()
            self.room_Table.delete(*self.room_Table.get_children())
            for i in rows:
                self.room_Table.insert("", "end", values=i)
        except Exception as e:
            messagebox.showerror("Database Error", f"Error fetching data: {e}", parent=self.root)
        finally:
            if conn and not conn.closed:
                conn.close()

    def get_cursor(self, event=""):
        try:
            cursor__row = self.room_Table.focus()
            if not cursor__row:
                return
            content = self.room_Table.item(cursor__row)
            row = content.get("values", [])
            if not row:
                return

            self.var_contact.set(row[0])
            self.var_checkin.set(row[1])
            self.var_checkout.set(row[2])
            self.var_roomtype.set(row[3])
            self.var_roomavailable.set(row[4])
            self.var_meal.set(row[5])
            self.var_noofdays.set(row[6])
        except Exception as e:
            messagebox.showerror("Selection Error", f"Error reading selected row: {e}", parent=self.root)

    def update(self):
        if self.var_contact.get() == "":
            messagebox.showerror("Error", "Please enter mobile number", parent=self.root)
            return
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("""UPDATE room SET checkin=%s, checkout=%s, roomtype=%s,
                roomavailable=%s, meal=%s, noofdays=%s WHERE contact=%s""", (
                self.var_checkin.get(), self.var_checkout.get(), self.var_roomtype.get(),
                self.var_roomavailable.get(), self.var_meal.get(), self.var_noofdays.get(),
                self.var_contact.get()))
            conn.commit()
            self.fetch_data()
            messagebox.showinfo("Update", "Room details have been updated successfully")
        except Exception as e:
            messagebox.showerror("Database Error", f"Update failed: {e}", parent=self.root)
        finally:
            if conn and not conn.closed:
                conn.close()

    def Delete(self):
        Delete = messagebox.askyesno("Hotel Management System", "Do you want to delete this room", parent=self.root)
        if not Delete:
            return
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM room WHERE contact=%s", (self.var_contact.get(),))
            conn.commit()
            self.fetch_data()
            messagebox.showinfo("Success", "Room booking deleted successfully", parent=self.root)
        except Exception as e:
            messagebox.showerror("Database Error", f"Error due to: {e}", parent=self.root)
        finally:
            if conn and not conn.closed:
                conn.close()

    def reset(self):
        self.var_contact.set("")
        self.var_checkin.set("")
        self.var_checkout.set("")
        self.var_roomtype.set("")
        self.var_roomavailable.set("")
        self.var_meal.set("")
        self.var_noofdays.set("")
        self.var_paidtax.set("")
        self.var_actualtotal.set("")
        self.var_total.set("")
        x = random.randint(1000, 9999)
        self.var__ref.set(str(x))

    def open_calendar(self, target_var):
        cal_win = Toplevel(self.root)
        cal_win.title("Select Date")
        cal_win.geometry("300x300")
        cal_win.configure(bg="white")

        now = datetime.now()
        self.cal_year = now.year
        self.cal_month = now.month

        header = Frame(cal_win, bg="white")
        header.pack(fill=X)

        def change_month(delta):
            self.cal_month += delta
            if self.cal_month > 12:
                self.cal_month = 1
                self.cal_year += 1
            elif self.cal_month < 1:
                self.cal_month = 12
                self.cal_year -= 1
            render_calendar()

        Button(header, text="<", command=lambda: change_month(-1), font=("arial", 12, "bold"),
               bg="black", fg="gold", width=3).pack(side=LEFT)
        self.cal_label = Label(header, font=("arial", 12, "bold"), bg="white")
        self.cal_label.pack(side=LEFT, expand=True)
        Button(header, text=">", command=lambda: change_month(1), font=("arial", 12, "bold"),
               bg="black", fg="gold", width=3).pack(side=RIGHT)

        days_frame = Frame(cal_win, bg="white")
        days_frame.pack(fill=X, padx=5)

        from calendar import month_name, monthrange
        for d in ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]:
            Label(days_frame, text=d, font=("arial", 9, "bold"), bg="gold", width=4).pack(side=LEFT)

        self.days_container = Frame(cal_win, bg="white")
        self.days_container.pack(fill=BOTH, expand=True, padx=5)

        def render_calendar():
            self.cal_label.config(text=f"{month_name[self.cal_month]} {self.cal_year}")
            for w in self.days_container.winfo_children():
                w.destroy()
            _, days_in_month = monthrange(self.cal_year, self.cal_month)
            first_weekday = datetime(self.cal_year, self.cal_month, 1).weekday()
            row, col = 0, first_weekday
            for day in range(1, days_in_month + 1):
                def select_day(d=day):
                    date_str = f"{d:02d}/{self.cal_month:02d}/{self.cal_year}"
                    target_var.set(date_str)
                    cal_win.destroy()
                btn = Button(self.days_container, text=str(day), command=select_day,
                             font=("arial", 9), width=4, bg="white", cursor="hand2")
                btn.grid(row=row, column=col, padx=1, pady=1)
                col += 1
                if col > 6:
                    col = 0
                    row += 1

        render_calendar()

    def search(self):
        search_value = self.txt_search.get().strip()
        search_column = self.search_var.get()
        if search_value == "":
            messagebox.showerror("Error", "Please enter a search value", parent=self.root)
            return

        allowed_columns = {"Contact": "contact", "Room": "roomavailable"}
        db_column = allowed_columns.get(search_column)
        if not db_column:
            messagebox.showerror("Error", "Invalid search column", parent=self.root)
            return

        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            query = f"SELECT * FROM room WHERE {db_column} LIKE %s"
            cursor.execute(query, (f"%{search_value}%",))
            rows = cursor.fetchall()
            self.room_Table.delete(*self.room_Table.get_children())
            for row in rows:
                self.room_Table.insert("", END, values=row)
            if not rows:
                messagebox.showinfo("Info", "No records found", parent=self.root)
        except Exception as e:
            messagebox.showerror("Search Error", f"Error during search: {e}", parent=self.root)
        finally:
            if conn and not conn.closed:
                conn.close()

    def fetch_contact(self):
        if self.var_contact.get() == "":
            messagebox.showerror("Error", "Please Enter Contact Number")
            return

        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()

            showDataframe = Frame(self.root, bd=4, relief=RIDGE, padx=2)
            showDataframe.place(x=455, y=55, width=300, height=180)

            fields = ["Name", "Gender", "Email", "Address", "Nationality"]
            db_cols = ["name", "Gender", "Email", "Address", "Nationality"]

            for i, (field, col) in enumerate(zip(fields, db_cols)):
                lbl = Label(showDataframe, text=f"{field}:", font=("arial", 12, "bold"))
                lbl.place(x=0, y=i * 30)

                cursor.execute(f"SELECT {col} FROM customer WHERE Mobile=%s", (self.var_contact.get(),))
                row = cursor.fetchone()
                val = row[0] if row else "N/A"

                lbl_val = Label(showDataframe, text=val, font=("arial", 12, "bold"))
                lbl_val.place(x=90, y=i * 30)

        except Exception as e:
            messagebox.showerror("Database Error", f"Error fetching contact: {e}", parent=self.root)
        finally:
            if conn and not conn.closed:
                conn.close()

    def Total(self):
        try:
            indate = datetime.strptime(self.var_checkin.get(), "%d/%m/%Y").date()
            outdate = datetime.strptime(self.var_checkout.get(), "%d/%m/%Y").date()
            no_of_days = abs((outdate - indate).days)
            self.var_noofdays.set(no_of_days)

            room_type = self.var_roomtype.get()
            meal = self.var_meal.get()

            daily_rate = PRICING.get(room_type, {}).get(meal, 0)
            if daily_rate == 0:
                messagebox.showwarning("Missing Info", "No pricing found for selected room type and meal")
                return

            total_cost = no_of_days * daily_rate
            tax = total_cost * TAX_RATE
            grand_total = total_cost + tax

            self.var_paidtax.set("Rs." + "%.2f" % tax)
            self.var_actualtotal.set("Rs." + "%.2f" % total_cost)
            self.var_total.set("Rs." + "%.2f" % grand_total)

        except ValueError:
            messagebox.showerror("Date Error", "Please enter dates in DD/MM/YYYY format", parent=self.root)
        except Exception as e:
            messagebox.showerror("Billing Error", f"Something went wrong:\n{e}")


if __name__ == "__main__":
    root = Tk()
    obj = roombooking(root)
    root.mainloop()
