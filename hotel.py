from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from customer import Cust_Win
from room import roombooking
from details import detailsroom
from report import ReportWindow
from checkout import CheckoutWindow
from staff import StaffWindow
from payment import PaymentWindow
from room_service import RoomServiceWindow
from checkin_log import CheckinLogWindow
from feedback import FeedbackWindow
from analytics import AnalyticsWindow
from notifications import NotificationWindow
from backup_restore import BackupWindow
from csv_export import CSVExportWindow
import os
from config import IMAGE_BASE


class HotelManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Hotel Management System")
        self.root.geometry("1550x800+0+0")

        img1_path = os.path.join(IMAGE_BASE, "hotel1.png")
        img1 = Image.open(img1_path)
        img1 = img1.resize((1550, 140), Image.Resampling.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)
        lblimg = Label(self.root, image=self.photoimg1, bd=4, relief=RIDGE)
        lblimg.place(x=0, y=0, width=1550, height=140)

        logo_path = os.path.join(IMAGE_BASE, "logohotel.png")
        img2 = Image.open(logo_path)
        img2 = img2.resize((230, 140), Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)
        lblimg = Label(self.root, image=self.photoimg2, bd=4, relief=RIDGE)
        lblimg.place(x=0, y=0, width=230, height=140)

        lbl_title = Label(self.root, text="HOTEL MANAGEMENT SYSTEM", font=("times new roman", 40, "bold"),
                          bg="black", fg="gold", bd=4, relief=RIDGE)
        lbl_title.place(x=0, y=140, width=1550, height=50)

        main_frame = Frame(self.root, bd=4, relief=RIDGE)
        main_frame.place(x=0, y=190, width=1550, height=620)

        lbl_menu = Label(main_frame, text="MENU", font=("times new roman", 20, "bold"),
                         bg="black", fg="gold", bd=4, relief=RIDGE)
        lbl_menu.place(x=0, y=0, width=230)

        btn_canvas = Canvas(main_frame, bd=0, highlightthickness=0)
        btn_canvas.place(x=0, y=35, width=228, height=580)

        scrollbar = Scrollbar(main_frame, orient=VERTICAL, command=btn_canvas.yview)
        scrollbar.place(x=228, y=35, height=580)

        btn_frame = Frame(btn_canvas)
        btn_canvas.create_window((0, 0), window=btn_frame, anchor="nw")
        btn_canvas.configure(yscrollcommand=scrollbar.set)

        buttons = [
            ("CUSTOMER", self.cust_details),
            ("ROOM BOOKING", self.roombooking),
            ("ROOM DETAILS", self.detailsroom),
            ("CHECKOUT", self.checkout),
            ("STAFF", self.staff_management),
            ("PAYMENTS", self.payments),
            ("ROOM SERVICE", self.room_service),
            ("CHECK-IN LOG", self.checkin_log),
            ("FEEDBACK", self.feedback),
            ("REPORTS", self.report),
            ("ANALYTICS", self.analytics),
            ("NOTIFICATIONS", self.notifications),
            ("CSV EXPORT", self.csv_export),
            ("BACKUP & RESTORE", self.backup_restore),
            ("LOGOUT", self.logout),
        ]

        for i, (text, cmd) in enumerate(buttons):
            color = "red" if text == "LOGOUT" else "black"
            btn = Button(btn_frame, text=text, command=cmd, width=22,
                         font=("times new roman", 11, "bold"), bg=color, fg="gold", bd=0, cursor="hand1")
            btn.grid(row=i, column=0, pady=1)

        btn_frame.update_idletasks()
        btn_canvas.config(scrollregion=btn_canvas.bbox("all"))

        slide_path = os.path.join(IMAGE_BASE, "slide3.jpg")
        img3 = Image.open(slide_path)
        img3 = img3.resize((1310, 590), Image.Resampling.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)
        lblimg1 = Label(main_frame, image=self.photoimg3, bd=4, relief=RIDGE)
        lblimg1.place(x=225, y=0, width=1310, height=590)

        myh_path = os.path.join(IMAGE_BASE, "myh.jpg")
        img4 = Image.open(myh_path)
        img4 = img4.resize((230, 210), Image.Resampling.LANCZOS)
        self.photoimg4 = ImageTk.PhotoImage(img4)
        lblimg1 = Label(main_frame, image=self.photoimg4, bd=4, relief=RIDGE)
        lblimg1.place(x=0, y=225, width=230, height=210)

        khana_path = os.path.join(IMAGE_BASE, "khana.jpg")
        img5 = Image.open(khana_path)
        img5 = img5.resize((230, 190), Image.Resampling.LANCZOS)
        self.photoimg5 = ImageTk.PhotoImage(img5)
        lblimg1 = Label(main_frame, image=self.photoimg5, bd=4, relief=RIDGE)
        lblimg1.place(x=0, y=420, width=230, height=190)

    def open_window(self, cls):
        win = Toplevel(self.root)
        cls(win)

    def cust_details(self):
        self.open_window(Cust_Win)

    def roombooking(self):
        self.open_window(roombooking)

    def detailsroom(self):
        self.open_window(detailsroom)

    def checkout(self):
        self.open_window(CheckoutWindow)

    def staff_management(self):
        self.open_window(StaffWindow)

    def payments(self):
        self.open_window(PaymentWindow)

    def room_service(self):
        self.open_window(RoomServiceWindow)

    def checkin_log(self):
        self.open_window(CheckinLogWindow)

    def feedback(self):
        self.open_window(FeedbackWindow)

    def report(self):
        self.open_window(ReportWindow)

    def analytics(self):
        self.open_window(AnalyticsWindow)

    def notifications(self):
        self.open_window(NotificationWindow)

    def csv_export(self):
        self.open_window(CSVExportWindow)

    def backup_restore(self):
        self.open_window(BackupWindow)

    def logout(self):
        self.root.destroy()


if __name__ == "__main__":
    root = Tk()
    obj = HotelManagementSystem(root)
    root.mainloop()
