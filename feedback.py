from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from config import get_connection


class FeedbackWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Guest Feedback")
        self.root.geometry("1100x550+250+180")

        lbl_title = Label(self.root, text="GUEST FEEDBACK & REVIEWS", font=("times new roman", 18, "bold"),
                          bg="black", fg="gold", bd=4, relief=RIDGE)
        lbl_title.pack(fill=X)

        form_frame = LabelFrame(self.root, text="Submit Feedback", font=("times new roman", 12, "bold"),
                                bd=2, relief=RIDGE, padx=10, pady=10)
        form_frame.place(x=5, y=50, width=400, height=300)

        fields = [("Contact:", "contact"), ("Customer Name:", "name"), ("Room No:", "roomno")]
        self.vars = {}
        for i, (label, key) in enumerate(fields):
            Label(form_frame, text=label, font=("arial", 11, "bold")).grid(row=i, column=0, sticky=W, pady=5)
            var = StringVar()
            ttk.Entry(form_frame, textvariable=var, font=("arial", 11), width=25).grid(row=i, column=1, padx=10, pady=5)
            self.vars[key] = var

        Label(form_frame, text="Rating:", font=("arial", 11, "bold")).grid(row=3, column=0, sticky=W, pady=5)
        self.var_rating = IntVar(value=5)
        rating_frame = Frame(form_frame)
        rating_frame.grid(row=3, column=1, sticky=W, padx=10)
        for i in range(1, 6):
            Radiobutton(rating_frame, text=str(i), variable=self.var_rating, value=i, font=("arial", 11)).pack(side=LEFT)

        Label(form_frame, text="Comment:", font=("arial", 11, "bold")).grid(row=4, column=0, sticky=W, pady=5)
        self.txt_comment = Text(form_frame, font=("arial", 11), width=28, height=4)
        self.txt_comment.grid(row=4, column=1, padx=10, pady=5)

        btn_frame = Frame(form_frame)
        btn_frame.grid(row=5, column=0, columnspan=2, pady=10)
        Button(btn_frame, text="Submit", command=self.submit_feedback, font=("arial", 10, "bold"),
               bg="black", fg="gold", width=10).grid(row=0, column=0, padx=5)
        Button(btn_frame, text="Reset", command=self.reset, font=("arial", 10, "bold"),
               bg="black", fg="gold", width=10).grid(row=0, column=1, padx=5)

        table_frame = LabelFrame(self.root, text="All Feedback", font=("times new roman", 12, "bold"),
                                 bd=2, relief=RIDGE)
        table_frame.place(x=415, y=50, width=670, height=470)

        scroll_y = Scrollbar(table_frame, orient=VERTICAL)
        self.tree = ttk.Treeview(table_frame,
                                 columns=("id", "name", "room", "rating", "comment", "date"),
                                 yscrollcommand=scroll_y.set, height=18)
        scroll_y.config(command=self.tree.yview)

        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Customer")
        self.tree.heading("room", text="Room")
        self.tree.heading("rating", text="Rating")
        self.tree.heading("comment", text="Comment")
        self.tree.heading("date", text="Date")

        self.tree["show"] = "headings"
        for col in ("id", "name", "room", "rating", "comment", "date"):
            self.tree.column(col, width=100)

        scroll_y.pack(side=RIGHT, fill=Y)
        self.tree.pack(fill=BOTH, expand=True)
        self.fetch_data()

    def submit_feedback(self):
        if self.vars["contact"].get() == "" or self.vars["name"].get() == "":
            messagebox.showerror("Error", "Contact and Name are required")
            return
        comment = self.txt_comment.get("1.0", END).strip()
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO feedback (contact, customer_name, roomno, rating, comment) VALUES (%s,%s,%s,%s,%s)",
                (self.vars["contact"].get(), self.vars["name"].get(), self.vars["roomno"].get(),
                 self.var_rating.get(), comment))
            conn.commit()
            messagebox.showinfo("Success", "Feedback submitted")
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
            cursor.execute("SELECT feedback_id, customer_name, roomno, rating, comment, feedback_date::date FROM feedback ORDER BY feedback_id DESC")
            rows = cursor.fetchall()
            self.tree.delete(*self.tree.get_children())
            for row in rows:
                self.tree.insert("", "end", values=row)
        except Exception as e:
            messagebox.showerror("Database Error", f"Error: {e}")
        finally:
            if conn and not conn.closed:
                conn.close()

    def reset(self):
        for var in self.vars.values():
            var.set("")
        self.var_rating.set(5)
        self.txt_comment.delete("1.0", END)
