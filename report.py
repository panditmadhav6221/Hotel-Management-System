from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from config import get_connection


class ReportWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Hotel Reports")
        self.root.geometry("900x500+300+150")

        lbl_title = Label(self.root, text="HOTEL REPORTS", font=("times new roman", 20, "bold"),
                          bg="black", fg="gold", bd=4, relief=RIDGE)
        lbl_title.pack(fill=X)

        stats_frame = Frame(self.root, bd=2, relief=RIDGE, padx=10, pady=10)
        stats_frame.place(x=10, y=50, width=430, height=430)

        Label(stats_frame, text="Statistics", font=("times new roman", 16, "bold")).pack(anchor=W)

        self.lbl_customers = Label(stats_frame, text="Total Customers: --", font=("arial", 13))
        self.lbl_customers.pack(anchor=W, pady=5)

        self.lbl_rooms = Label(stats_frame, text="Total Rooms: --", font=("arial", 13))
        self.lbl_rooms.pack(anchor=W, pady=5)

        self.lbl_bookings = Label(stats_frame, text="Active Bookings: --", font=("arial", 13))
        self.lbl_bookings.pack(anchor=W, pady=5)

        self.lbl_revenue = Label(stats_frame, text="Estimated Revenue: --", font=("arial", 13))
        self.lbl_revenue.pack(anchor=W, pady=5)

        btn_refresh = Button(stats_frame, text="Refresh", command=self.load_stats,
                             font=("arial", 12, "bold"), bg="black", fg="gold", width=15)
        btn_refresh.pack(pady=20)

        recent_frame = Frame(self.root, bd=2, relief=RIDGE, padx=10, pady=10)
        recent_frame.place(x=450, y=50, width=430, height=430)

        Label(recent_frame, text="Recent Bookings", font=("times new roman", 16, "bold")).pack(anchor=W)

        cols = ("contact", "checkin", "checkout", "roomtype")
        self.tree = ttk.Treeview(recent_frame, columns=cols, show="headings", height=15)

        self.tree.heading("contact", text="Contact")
        self.tree.heading("checkin", text="Check-in")
        self.tree.heading("checkout", text="Check-out")
        self.tree.heading("roomtype", text="Room Type")

        for c in cols:
            self.tree.column(c, width=100)

        self.tree.pack(fill=BOTH, expand=True)
        self.load_stats()

    def load_stats(self):
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute("SELECT COUNT(*) FROM customer")
            total_customers = cursor.fetchone()[0]
            self.lbl_customers.config(text=f"Total Customers: {total_customers}")

            cursor.execute("SELECT COUNT(*) FROM details")
            total_rooms = cursor.fetchone()[0]
            self.lbl_rooms.config(text=f"Total Rooms: {total_rooms}")

            cursor.execute("SELECT COUNT(*) FROM room")
            active_bookings = cursor.fetchone()[0]
            self.lbl_bookings.config(text=f"Active Bookings: {active_bookings}")

            cursor.execute("SELECT SUM(CAST(REPLACE(REPLACE(var_total, 'Rs.', ''), ',', '') AS DECIMAL(10,2))) FROM room")
            result = cursor.fetchone()[0]
            revenue = float(result) if result else 0.0
            self.lbl_revenue.config(text=f"Estimated Revenue: Rs.{revenue:.2f}")

            cursor.execute("SELECT * FROM room ORDER BY checkin DESC LIMIT 10")
            rows = cursor.fetchall()
            self.tree.delete(*self.tree.get_children())
            for row in rows:
                self.tree.insert("", "end", values=row[:4])

        except Exception as e:
            messagebox.showerror("Database Error", f"Error loading report: {e}", parent=self.root)
        finally:
            if conn and not conn.closed:
                conn.close()
