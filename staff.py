from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from config import get_connection


class StaffWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Staff Management")
        self.root.geometry("1100x550+250+180")

        lbl_title = Label(self.root, text="STAFF MANAGEMENT", font=("times new roman", 18, "bold"),
                          bg="black", fg="gold", bd=4, relief=RIDGE)
        lbl_title.pack(fill=X)

        form_frame = LabelFrame(self.root, text="Staff Details", font=("times new roman", 12, "bold"),
                                bd=2, relief=RIDGE, padx=10, pady=10)
        form_frame.place(x=5, y=50, width=400, height=480)

        fields = [("Name:", "name"), ("Role:", "role"), ("Phone:", "phone"),
                  ("Email:", "email"), ("Address:", "address"), ("Salary:", "salary")]

        self.vars = {}
        for i, (label, key) in enumerate(fields):
            Label(form_frame, text=label, font=("arial", 11, "bold")).grid(row=i, column=0, sticky=W, pady=5)
            var = StringVar()
            ttk.Entry(form_frame, textvariable=var, font=("arial", 11), width=25).grid(row=i, column=1, padx=10, pady=5)
            self.vars[key] = var

        Label(form_frame, text="Status:", font=("arial", 11, "bold")).grid(row=6, column=0, sticky=W, pady=5)
        self.var_status = StringVar(value="Active")
        ttk.Combobox(form_frame, textvariable=self.var_status, font=("arial", 11),
                     values=["Active", "Inactive"], state="readonly", width=22).grid(row=6, column=1, padx=10, pady=5)

        btn_frame = Frame(form_frame)
        btn_frame.grid(row=7, column=0, columnspan=2, pady=15)

        Button(btn_frame, text="Add", command=self.add_staff, font=("arial", 10, "bold"),
               bg="black", fg="gold", width=8).grid(row=0, column=0, padx=5)
        Button(btn_frame, text="Update", command=self.update_staff, font=("arial", 10, "bold"),
               bg="black", fg="gold", width=8).grid(row=0, column=1, padx=5)
        Button(btn_frame, text="Delete", command=self.delete_staff, font=("arial", 10, "bold"),
               bg="black", fg="gold", width=8).grid(row=0, column=2, padx=5)
        Button(btn_frame, text="Reset", command=self.reset, font=("arial", 10, "bold"),
               bg="black", fg="gold", width=8).grid(row=0, column=3, padx=5)

        table_frame = LabelFrame(self.root, text="Staff Records", font=("times new roman", 12, "bold"),
                                 bd=2, relief=RIDGE)
        table_frame.place(x=415, y=50, width=670, height=480)

        scroll_y = Scrollbar(table_frame, orient=VERTICAL)
        self.tree = ttk.Treeview(table_frame, columns=("id", "name", "role", "phone", "email", "salary", "status"),
                                 yscrollcommand=scroll_y.set, height=18)
        scroll_y.config(command=self.tree.yview)

        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Name")
        self.tree.heading("role", text="Role")
        self.tree.heading("phone", text="Phone")
        self.tree.heading("email", text="Email")
        self.tree.heading("salary", text="Salary")
        self.tree.heading("status", text="Status")

        self.tree["show"] = "headings"
        for col in ("id", "name", "role", "phone", "email", "salary", "status"):
            self.tree.column(col, width=90)

        scroll_y.pack(side=RIGHT, fill=Y)
        self.tree.pack(fill=BOTH, expand=True)
        self.tree.bind("<ButtonRelease-1>", self.get_cursor)
        self.fetch_data()

    def add_data(self, query, values):
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(query, values)
            conn.commit()
            self.fetch_data()
            return True
        except Exception as e:
            messagebox.showerror("Database Error", f"Error: {e}")
            return False
        finally:
            if conn and not conn.closed:
                conn.close()

    def add_staff(self):
        if self.vars["name"].get() == "" or self.vars["role"].get() == "":
            messagebox.showerror("Error", "Name and Role are required")
            return
        query = "INSERT INTO staff (name, role, phone, email, address, salary, status) VALUES (%s,%s,%s,%s,%s,%s,%s)"
        values = (self.vars["name"].get(), self.vars["role"].get(), self.vars["phone"].get(),
                  self.vars["email"].get(), self.vars["address"].get(), self.vars["salary"].get(),
                  self.var_status.get())
        if self.add_data(query, values):
            messagebox.showinfo("Success", "Staff added successfully")
            self.reset()

    def update_staff(self):
        if self.vars["name"].get() == "":
            messagebox.showerror("Error", "Select a staff to update")
            return
        if not hasattr(self, 'selected_id'):
            return
        query = "UPDATE staff SET name=%s, role=%s, phone=%s, email=%s, address=%s, salary=%s, status=%s WHERE staff_id=%s"
        values = (self.vars["name"].get(), self.vars["role"].get(), self.vars["phone"].get(),
                  self.vars["email"].get(), self.vars["address"].get(), self.vars["salary"].get(),
                  self.var_status.get(), self.selected_id)
        if self.add_data(query, values):
            messagebox.showinfo("Success", "Staff updated successfully")
            self.reset()

    def delete_staff(self):
        if not hasattr(self, 'selected_id'):
            messagebox.showerror("Error", "Select a staff to delete")
            return
        confirm = messagebox.askyesno("Confirm", "Delete this staff member?")
        if confirm:
            query = "DELETE FROM staff WHERE staff_id=%s"
            self.add_data(query, (self.selected_id,))
            messagebox.showinfo("Success", "Staff deleted")
            self.reset()

    def fetch_data(self):
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT staff_id, name, role, phone, email, salary, status FROM staff")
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
            self.vars["name"].set(row[1])
            self.vars["role"].set(row[2])
            self.vars["phone"].set(row[3])
            self.vars["email"].set(row[4])
            self.vars["salary"].set(row[5])
            self.var_status.set(row[6])
        except Exception as e:
            messagebox.showerror("Error", f"Error: {e}")

    def reset(self):
        for var in self.vars.values():
            var.set("")
        self.var_status.set("Active")
        if hasattr(self, 'selected_id'):
            del self.selected_id
