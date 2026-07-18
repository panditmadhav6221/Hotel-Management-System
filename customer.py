from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk
import random
from tkinter import messagebox
import os
from config import get_connection, IMAGE_BASE


class Cust_Win:
    def __init__(self, root):
        self.root = root
        self.root.title("Hotel Management System")
        self.root.geometry("1295x550+230+220")

        self.var__ref = StringVar()
        x = random.randint(1000, 9999)
        self.var__ref.set(str(x))

        self.var_cust_name = StringVar()
        self.var_mother = StringVar()
        self.var_gender = StringVar()
        self.var_post = StringVar()
        self.var_mobile = StringVar()
        self.var_email = StringVar()
        self.var_nationality = StringVar()
        self.var_address = StringVar()
        self.var_id_proof = StringVar()
        self.var_id_number = StringVar()

        lbl_title = Label(self.root, text="ADD CUSTOMER DETAILS", font=("times new roman", 18, "bold"),
                          bg="black", fg="gold", bd=4, relief=RIDGE)
        lbl_title.place(x=0, y=0, width=1295, height=50)

        logo_path = os.path.join(IMAGE_BASE, "logohotel.png")
        img2 = Image.open(logo_path)
        img2 = img2.resize((100, 40), Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)
        lblimg = Label(self.root, image=self.photoimg2, bd=0, relief=RIDGE)
        lblimg.place(x=5, y=2, width=100, height=40)

        labelframeleft = LabelFrame(self.root, bd=2, relief=RIDGE, text="Customer details",
                                    font=("times new roman", 12, "bold"), padx=2)
        labelframeleft.place(x=5, y=50, width=425, height=490)

        lbl_cust_ref = Label(labelframeleft, text="Customer ref :", font=("times new roman", 12, "bold"), padx=2, pady=6)
        lbl_cust_ref.grid(row=0, column=0, sticky=W)
        enty_ref = ttk.Entry(labelframeleft, textvariable=self.var__ref, font=("times new roman", 13, "bold"), width=29, state="readonly")
        enty_ref.grid(row=0, column=1)

        cname = Label(labelframeleft, font=("arial", 12, "bold"), text="Customer Name:", padx=2, pady=6)
        cname.grid(row=1, column=0, sticky=W)
        txtcname = ttk.Entry(labelframeleft, textvariable=self.var_cust_name, font=("arial", 13, "bold"), width=29)
        txtcname.grid(row=1, column=1)

        lblmname = Label(labelframeleft, font=("arial", 12, "bold"), text="Mother Name:", padx=2, pady=6)
        lblmname.grid(row=2, column=0, sticky=W)
        txtmname = ttk.Entry(labelframeleft, textvariable=self.var_mother, font=("arial", 13, "bold"), width=29)
        txtmname.grid(row=2, column=1)

        label__gender = Label(labelframeleft, font=("arial", 12, "bold"), text="Gender:", padx=2, pady=6)
        label__gender.grid(row=3, column=0, sticky=W)
        combo_gender = ttk.Combobox(labelframeleft, textvariable=self.var_gender, font=("arial", 12, "bold"), width=27, state="read only")
        combo_gender["value"] = ("Male", "Female", "Other")
        combo_gender.current(0)
        combo_gender.grid(row=3, column=1)

        lblpostcode = Label(labelframeleft, font=("arial", 12, "bold"), text="Post code:", padx=2, pady=6)
        lblpostcode.grid(row=4, column=0, sticky=W)
        txtPostCode = ttk.Entry(labelframeleft, textvariable=self.var_post, font=("arial", 13, "bold"), width=29)
        txtPostCode.grid(row=4, column=1)

        lblMobile = Label(labelframeleft, font=("arial", 12, "bold"), text="Mobile number:", padx=2, pady=6)
        lblMobile.grid(row=5, column=0, sticky=W)
        txtMobile = ttk.Entry(labelframeleft, textvariable=self.var_mobile, font=("arial", 13, "bold"), width=29)
        txtMobile.grid(row=5, column=1)

        lblEmail = Label(labelframeleft, font=("arial", 12, "bold"), text="Email:", padx=2, pady=6)
        lblEmail.grid(row=6, column=0, sticky=W)
        txtEmail = ttk.Entry(labelframeleft, textvariable=self.var_email, font=("arial", 13, "bold"), width=29)
        txtEmail.grid(row=6, column=1)

        lblNationality = Label(labelframeleft, font=("arial", 12, "bold"), text="Nationality:", padx=2, pady=6)
        lblNationality.grid(row=7, column=0, sticky=W)
        combo_Nationality = ttk.Combobox(labelframeleft, textvariable=self.var_nationality, font=("arial", 12, "bold"), width=27, state="read only")
        combo_Nationality["value"] = ("Indian", "American", "British")
        combo_Nationality.current(0)
        combo_Nationality.grid(row=7, column=1)

        lblIdProof = Label(labelframeleft, font=("arial", 12, "bold"), text="Id Proof Type:", padx=2, pady=6)
        lblIdProof.grid(row=8, column=0, sticky=W)
        combo_Id = ttk.Combobox(labelframeleft, textvariable=self.var_id_proof, font=("arial", 12, "bold"), width=27, state="read only")
        combo_Id["value"] = ("AdharCard", "DrivingLicence", "Passport", "PanCard")
        combo_Id.current(0)
        combo_Id.grid(row=8, column=1)

        lblIdNumber = Label(labelframeleft, font=("arial", 12, "bold"), text="Id Number:", padx=2, pady=6)
        lblIdNumber.grid(row=9, column=0, sticky=W)
        txtIdNmber = ttk.Entry(labelframeleft, textvariable=self.var_id_number, font=("arial", 13, "bold"), width=29)
        txtIdNmber.grid(row=9, column=1)

        lblAdress = Label(labelframeleft, font=("arial", 12, "bold"), text="Address:", padx=2, pady=6)
        lblAdress.grid(row=10, column=0, sticky=W)
        txtAdress = ttk.Entry(labelframeleft, textvariable=self.var_address, font=("arial", 13, "bold"), width=29)
        txtAdress.grid(row=10, column=1)

        btn__frame = Frame(labelframeleft, bd=2, relief=RIDGE)
        btn__frame.place(x=0, y=400, width=412, height=40)

        btnAdd = Button(btn__frame, text="Add", command=self.add__data, font=("arial", 12, "bold"), bg="black", fg="gold", width=9)
        btnAdd.grid(row=0, column=0, padx=1)

        btnUpdate = Button(btn__frame, text="Update", command=self.update, font=("arial", 12, "bold"), bg="black", fg="gold", width=9)
        btnUpdate.grid(row=0, column=1, padx=1)

        btnDelete = Button(btn__frame, text="Delete", command=self.Delete, font=("arial", 12, "bold"), bg="black", fg="gold", width=9)
        btnDelete.grid(row=0, column=2, padx=1)

        btnReset = Button(btn__frame, text="Reset", command=self.reset, font=("arial", 12, "bold"), bg="black", fg="gold", width=9)
        btnReset.grid(row=0, column=3, padx=1)

        Table__frame = LabelFrame(self.root, bd=2, relief=RIDGE, text="VIEW DETAILS AND SEARCH SYSTEM",
                                  font=("times new roman", 12, "bold"), padx=2)
        Table__frame.place(x=435, y=50, width=860, height=490)

        lblSearchBy = Label(Table__frame, font=("arial", 12, "bold"), text="SEARCH BY:", bg="red", fg="white")
        lblSearchBy.grid(row=0, column=0, sticky=W, padx=2)

        self.search_var = StringVar()
        combo_Search = ttk.Combobox(Table__frame, textvariable=self.search_var, font=("arial", 12, "bold"), width=24, state="readonly")
        combo_Search["value"] = ("Mobile", "Ref")
        combo_Search.current(0)
        combo_Search.grid(row=0, column=1, padx=2)

        self.txt_search = StringVar()
        txtSearch = ttk.Entry(Table__frame, textvariable=self.txt_search, font=("arial", 13, "bold"), width=24)
        txtSearch.grid(row=0, column=2, padx=2)

        btnSearch = Button(Table__frame, text="Search", command=self.search, font=("arial", 12, "bold"), bg="blue", fg="white", width=9)
        btnSearch.grid(row=0, column=3, padx=1)

        btnShowAll = Button(Table__frame, text="Show All", command=self.fetch_data, font=("arial", 12, "bold"), bg="blue", fg="White", width=9)
        btnShowAll.grid(row=0, column=4, padx=1)

        details_table = Frame(Table__frame, bd=2, relief=RIDGE)
        details_table.place(x=0, y=50, width=860, height=350)

        scroll_x = ttk.Scrollbar(details_table, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(details_table, orient=VERTICAL)

        self.cust_Details_Table = ttk.Treeview(details_table,
                                                column=("ref", "name", "mother", "gender", "post", "mobile",
                                                        "email", "nationality", "idproof", "idnumber", "address"),
                                                xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.cust_Details_Table.xview)
        scroll_y.config(command=self.cust_Details_Table.yview)

        self.cust_Details_Table.heading("ref", text="Refer No")
        self.cust_Details_Table.heading("name", text="Name")
        self.cust_Details_Table.heading("mother", text="Mother Name")
        self.cust_Details_Table.heading("gender", text="Gender")
        self.cust_Details_Table.heading("post", text="PostCode")
        self.cust_Details_Table.heading("mobile", text="Mobile")
        self.cust_Details_Table.heading("email", text="Email")
        self.cust_Details_Table.heading("nationality", text="Nationality")
        self.cust_Details_Table.heading("idproof", text="Id Proof")
        self.cust_Details_Table.heading("idnumber", text="Id Number")
        self.cust_Details_Table.heading("address", text="Address")

        self.cust_Details_Table["show"] = "headings"

        for col in ("ref", "name", "mother", "gender", "post", "mobile",
                     "email", "nationality", "idproof", "idnumber", "address"):
            self.cust_Details_Table.column(col, width=100)

        self.cust_Details_Table.pack(fill=BOTH, expand=1)
        self.cust_Details_Table.bind("<ButtonRelease-1>", self.get_cursor)
        self.fetch_data()

    def add__data(self):
        if self.var_mobile.get() == "" or self.var_cust_name.get() == "":
            messagebox.showerror("Error", "All fields are required")
            return
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                """INSERT INTO customer (Ref, Name, Mother, Gender, PostCode, Mobile, Email, Nationality, IdProof, IdNumber, Address)
                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                (
                    self.var__ref.get(), self.var_cust_name.get(), self.var_mother.get(),
                    self.var_gender.get(), self.var_post.get(), self.var_mobile.get(),
                    self.var_email.get(), self.var_nationality.get(), self.var_id_proof.get(),
                    self.var_id_number.get(), self.var_address.get()))
            conn.commit()
            self.fetch_data()
            messagebox.showinfo("Success", "Customer has been added", parent=self.root)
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
            cursor.execute("SELECT * FROM customer")
            rows = cursor.fetchall()
            self.cust_Details_Table.delete(*self.cust_Details_Table.get_children())
            for row in rows:
                self.cust_Details_Table.insert("", "end", values=row)
        except Exception as e:
            messagebox.showerror("Database Error", f"Error fetching data: {e}", parent=self.root)
        finally:
            if conn and not conn.closed:
                conn.close()

    def get_cursor(self, event=""):
        try:
            cursor__row = self.cust_Details_Table.focus()
            if not cursor__row:
                return
            content = self.cust_Details_Table.item(cursor__row)
            row = content.get("values", [])
            if not row:
                return

            self.var__ref.set(row[0])
            self.var_cust_name.set(row[1])
            self.var_mother.set(row[2])
            self.var_gender.set(row[3])
            self.var_post.set(row[4])
            self.var_mobile.set(row[5])
            self.var_email.set(row[6])
            self.var_nationality.set(row[7])
            self.var_id_proof.set(row[8])
            self.var_id_number.set(row[9])
            self.var_address.set(row[10])
        except Exception as e:
            messagebox.showerror("Selection Error", f"Error reading selected row: {e}", parent=self.root)

    def update(self):
        if self.var_mobile.get() == "":
            messagebox.showerror("Error", "Please enter mobile number", parent=self.root)
            return
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("""UPDATE customer SET
                Name=%s, Mother=%s, Gender=%s, PostCode=%s, Mobile=%s,
                Email=%s, Nationality=%s, IdProof=%s, IdNumber=%s, Address=%s
                WHERE Ref=%s""", (
                self.var_cust_name.get(), self.var_mother.get(), self.var_gender.get(),
                self.var_post.get(), self.var_mobile.get(), self.var_email.get(),
                self.var_nationality.get(), self.var_id_proof.get(), self.var_id_number.get(),
                self.var_address.get(), self.var__ref.get()))
            conn.commit()
            self.fetch_data()
            messagebox.showinfo("Update", "Customer details have been updated successfully", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"Update failed: {e}", parent=self.root)
        finally:
            if conn and not conn.closed:
                conn.close()

    def Delete(self):
        mDelete = messagebox.askyesno("Hotel Management System", "Do you want to delete this customer", parent=self.root)
        if not mDelete:
            return
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM customer WHERE Ref=%s", (self.var__ref.get(),))
            conn.commit()
            self.fetch_data()
            messagebox.showinfo("Success", "Customer deleted successfully", parent=self.root)
        except Exception as e:
            messagebox.showerror("Database Error", f"Error due to: {e}", parent=self.root)
        finally:
            if conn and not conn.closed:
                conn.close()

    def reset(self):
        self.var__ref.set(str(random.randint(1000, 9999)))
        self.var_cust_name.set("")
        self.var_mother.set("")
        self.var_gender.set("Male")
        self.var_post.set("")
        self.var_mobile.set("")
        self.var_email.set("")
        self.var_nationality.set("Indian")
        self.var_id_proof.set("AdharCard")
        self.var_id_number.set("")
        self.var_address.set("")

    def search(self):
        search_value = self.txt_search.get().strip()
        search_column = self.search_var.get()
        if search_value == "":
            messagebox.showerror("Error", "Please enter a search value", parent=self.root)
            return

        allowed_columns = {"Mobile": "Mobile", "Ref": "Ref"}
        db_column = allowed_columns.get(search_column)
        if not db_column:
            messagebox.showerror("Error", "Invalid search column", parent=self.root)
            return

        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            query = f"SELECT * FROM customer WHERE {db_column} LIKE %s"
            cursor.execute(query, (f"%{search_value}%",))
            rows = cursor.fetchall()
            self.cust_Details_Table.delete(*self.cust_Details_Table.get_children())
            for row in rows:
                self.cust_Details_Table.insert("", END, values=row)
            if not rows:
                messagebox.showinfo("Info", "No records found", parent=self.root)
        except Exception as e:
            messagebox.showerror("Search Error", f"Error during search: {e}", parent=self.root)
        finally:
            if conn and not conn.closed:
                conn.close()


if __name__ == "__main__":
    root = Tk()
    obj = Cust_Win(root)
    root.mainloop()
