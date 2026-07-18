from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from config import get_connection


class AnalyticsWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Revenue Analytics")
        self.root.geometry("1000x600+280+120")

        lbl_title = Label(self.root, text="REVENUE ANALYTICS", font=("times new roman", 18, "bold"),
                          bg="black", fg="gold", bd=4, relief=RIDGE)
        lbl_title.pack(fill=X)

        stats_frame = Frame(self.root, bd=2, relief=RIDGE, padx=10, pady=10)
        stats_frame.pack(fill=X, padx=10, pady=5)

        self.lbl_revenue = Label(stats_frame, text="Total Revenue: Rs.0.00", font=("arial", 13, "bold"), fg="green")
        self.lbl_revenue.pack(side=LEFT, padx=20)
        self.lbl_bookings = Label(stats_frame, text="Total Bookings: 0", font=("arial", 13, "bold"), fg="blue")
        self.lbl_bookings.pack(side=LEFT, padx=20)
        self.lbl_avg = Label(stats_frame, text="Avg/Booking: Rs.0.00", font=("arial", 13, "bold"), fg="purple")
        self.lbl_avg.pack(side=LEFT, padx=20)

        Button(stats_frame, text="Refresh", command=self.load_charts, font=("arial", 11, "bold"),
               bg="black", fg="gold").pack(side=RIGHT, padx=10)

        self.chart_frame = Frame(self.root, bd=2, relief=RIDGE)
        self.chart_frame.pack(fill=BOTH, expand=True, padx=10, pady=5)

        self.load_charts()

    def load_charts(self):
        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute("SELECT COALESCE(SUM(amount), 0) FROM payments WHERE status='Paid'")
            total = float(cursor.fetchone()[0])
            self.lbl_revenue.config(text=f"Total Revenue: Rs.{total:.2f}")

            cursor.execute("SELECT COUNT(*) FROM room")
            bookings = cursor.fetchone()[0]
            self.lbl_bookings.config(text=f"Total Bookings: {bookings}")

            avg = total / bookings if bookings > 0 else 0
            self.lbl_avg.config(text=f"Avg/Booking: Rs.{avg:.2f}")

            for w in self.chart_frame.winfo_children():
                w.destroy()

            fig = Figure(figsize=(9, 4), dpi=100)

            cursor.execute("""
                SELECT roomtype, COUNT(*) FROM room GROUP BY roomtype
            """)
            room_data = cursor.fetchall()
            if room_data:
                ax1 = fig.add_subplot(121)
                types = [r[0] for r in room_data]
                counts = [r[1] for r in room_data]
                colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
                ax1.bar(types, counts, color=colors[:len(types)])
                ax1.set_title("Bookings by Room Type")
                ax1.set_ylabel("Count")

            cursor.execute("""
                SELECT payment_method, COALESCE(SUM(amount), 0) FROM payments WHERE status='Paid' GROUP BY payment_method
            """)
            pay_data = cursor.fetchall()
            if pay_data:
                ax2 = fig.add_subplot(122)
                methods = [p[0] for p in pay_data]
                amounts = [float(p[1]) for p in pay_data]
                colors2 = ['#FFD93D', '#6BCB77', '#4D96FF', '#FF6B6B']
                ax2.pie(amounts, labels=methods, autopct='%1.1f%%', colors=colors2[:len(methods)])
                ax2.set_title("Revenue by Payment Method")

            canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill=BOTH, expand=True)

        except Exception as e:
            messagebox.showerror("Database Error", f"Error: {e}")
        finally:
            if conn and not conn.closed:
                conn.close()
