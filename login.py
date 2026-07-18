from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import hashlib
import os
from config import get_connection, IMAGE_BASE
from hotel import HotelManagementSystem
from register import Register


def main():
    win = Tk()
    app = Login_Window(win)
    win.mainloop()


class Login_Window:
    def __init__(self, root):
        self.root = root
        self.root.title("Login")
        self.root.geometry("1550x800+0+0")
        self.var_email = StringVar()
        self.var_pass = StringVar()

        bg_path = os.path.join(IMAGE_BASE, "SDT_Zoom-Backgrounds_April-8_Windansea-1-logo-1.jpg")
        self.bg = ImageTk.PhotoImage(file=bg_path)
        lbl_bg = Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)

        frame = Frame(self.root, bg="black")
        frame.place(x=610, y=170, width=340, height=450)

        img1 = Image.open(os.path.join(IMAGE_BASE, "LoginIconAppl.png"))
        img1 = img1.resize((100, 100), Image.Resampling.LANCZOS)
        self.photoimage1 = ImageTk.PhotoImage(img1)
        lblimg1 = Label(image=self.photoimage1, bg="black", borderwidth=0)
        lblimg1.place(x=730, y=175, width=100, height=100)

        get_str = Label(frame, text="Get Started", font=("times new roman", 20, "bold"), fg="white", bg="black")
        get_str.place(x=95, y=100)

        username = Label(frame, text="Username", font=("times new roman", 15, "bold"), fg="white", bg="black")
        username.place(x=70, y=155)

        self.txtuser = ttk.Entry(frame, font=("times new roman", 15, "bold"))
        self.txtuser.place(x=40, y=180, width=270)

        password = Label(frame, text="Password", font=("times new roman", 15, "bold"), fg="white", bg="black")
        password.place(x=70, y=225)

        self.txtpass = ttk.Entry(frame, font=("times new roman", 15, "bold"), show="*")
        self.txtpass.place(x=40, y=250, width=270)

        img2 = Image.open(os.path.join(IMAGE_BASE, "LoginIconAppl.png"))
        img2 = img2.resize((25, 25), Image.Resampling.LANCZOS)
        self.photoimage2 = ImageTk.PhotoImage(img2)
        lblimg2 = Label(image=self.photoimage2, bg="black", borderwidth=0)
        lblimg2.place(x=650, y=323, width=25, height=25)

        img3 = Image.open(os.path.join(IMAGE_BASE, "lock-512.png"))
        img3 = img3.resize((25, 25), Image.Resampling.LANCZOS)
        self.photoimage3 = ImageTk.PhotoImage(img3)
        lblimg3 = Label(image=self.photoimage3, bg="black", borderwidth=0)
        lblimg3.place(x=650, y=395, width=25, height=25)

        loginbtn = Button(frame, command=self.login_action, text="login", borderwidth=3,
                          font=("times new roman", 15, "bold"), bd=3, relief=RAISED, cursor="hand2",
                          fg="white", bg="red", activeforeground="white", activebackground="red")
        loginbtn.place(x=110, y=300, width=120, height=35)

        registerbtn = Button(frame, text="New User Register", command=self.register_window,
                             font=("times new roman", 10, "bold"), borderwidth=0, relief=RIDGE,
                             fg="white", bg="black", activeforeground="white", activebackground="black")
        registerbtn.place(x=15, y=350, width=160)

        forgetbtn = Button(frame, text="Forget Password", command=self.forget_pass,
                           font=("times new roman", 10, "bold"), borderwidth=0, relief=RIDGE,
                           fg="white", bg="black", activeforeground="white", activebackground="black")
        forgetbtn.place(x=10, y=370, width=160)

    def register_window(self):
        self.new_window = Toplevel(self.root)
        self.app = Register(self.new_window)

    def login_action(self):
        email = self.txtuser.get().strip()
        password = self.txtpass.get().strip()

        if email == "" or password == "":
            messagebox.showerror("Error", "All Fields Required")
            return

        hashed_password = hashlib.sha256(password.encode()).hexdigest()

        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT fname, role FROM register WHERE email=%s AND password=%s", (email, hashed_password))
            row = cursor.fetchone()

            if row is None:
                messagebox.showerror("Error", "Invalid username & password")
            else:
                name = row[0]
                role = row[1] if row[1] else "admin"
                open_main = messagebox.askyesno("Access", f"Welcome {name}!\nRole: {role.upper()}\nProceed?")
                if open_main:
                    self.new_window = Toplevel(self.root)
                    self.app = HotelManagementSystem(self.new_window)

        except Exception as err:
            messagebox.showerror("Database Error", f"Error: {err}")
        finally:
            if conn and not conn.closed:
                conn.close()

    def reset_pass(self):
        if self.combo_security_Q.get() == "Select":
            messagebox.showerror("Error", "Please select a security question", parent=self.root2)
        elif self.txt_security.get() == "":
            messagebox.showerror("Error", "Please enter the answer", parent=self.root2)
        elif self.txt_newpass.get() == "":
            messagebox.showerror("Error", "Please enter the new password", parent=self.root2)
        else:
            try:
                conn = get_connection()
                cursor = conn.cursor()
                query = "SELECT * FROM register WHERE email=%s AND securityQ=%s AND securityA=%s"
                values = (self.txtuser.get(), self.combo_security_Q.get(), self.txt_security.get())
                cursor.execute(query, values)
                row = cursor.fetchone()

                if row is None:
                    messagebox.showerror("Error", "Please enter the correct answer", parent=self.root2)
                else:
                    hashed_password = hashlib.sha256(self.txt_newpass.get().encode()).hexdigest()
                    update_query = "UPDATE register SET password=%s WHERE email=%s"
                    cursor.execute(update_query, (hashed_password, self.txtuser.get()))
                    conn.commit()
                    messagebox.showinfo("Info", "Your password has been reset. Please login with the new password.", parent=self.root2)
                    self.root2.destroy()

            except Exception as err:
                messagebox.showerror("Database Error", f"Error: {err}", parent=self.root2)
            finally:
                if not conn.closed:
                    cursor.close()
                    conn.close()

    def forget_pass(self):
        if self.txtuser.get() == "":
            messagebox.showerror("Error", "Please enter the email address to reset password")
        else:
            try:
                conn = get_connection()
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM register WHERE email=%s", (self.txtuser.get(),))
                row = cursor.fetchone()
                conn.close()

                if row is None:
                    messagebox.showerror("Error", "Please enter a valid email address")
                else:
                    self.root2 = Toplevel()
                    self.root2.title("Forget Password")
                    self.root2.geometry("340x450+610+170")
                    self.root2.configure(bg="white")

                    Label(self.root2, text="Forget Password", font=("times new roman", 20, "bold"), fg="red", bg="white").place(x=0, y=10, relwidth=1)

                    Label(self.root2, text="Select Security Question", font=("times new roman", 15, "bold"), fg="black", bg="white").place(x=50, y=80)
                    self.combo_security_Q = ttk.Combobox(self.root2, font=("times new roman", 15, "bold"), state="readonly")
                    self.combo_security_Q["values"] = ("Select", "Your Birth Place", "Your Bestfriend Name", "Your Pet Name", "Your Girlfriend Name")
                    self.combo_security_Q.place(x=50, y=110, width=250)
                    self.combo_security_Q.current(0)

                    Label(self.root2, text="Security Answer", font=("times new roman", 15, "bold"), fg="black", bg="white").place(x=50, y=150)
                    self.txt_security = ttk.Entry(self.root2, font=("times new roman", 15, "bold"))
                    self.txt_security.place(x=50, y=180, width=250)

                    Label(self.root2, text="New Password", font=("times new roman", 15, "bold"), fg="black", bg="white").place(x=50, y=220)
                    self.txt_newpass = ttk.Entry(self.root2, font=("times new roman", 15, "bold"), show="*")
                    self.txt_newpass.place(x=50, y=250, width=250)

                    Button(self.root2, text="Reset", command=self.reset_pass, font=("times new roman", 15, "bold"), fg="white", bg="green").place(x=100, y=290)

            except Exception as err:
                messagebox.showerror("Database Error", f"Error: {err}")


if __name__ == "__main__":
    main()
