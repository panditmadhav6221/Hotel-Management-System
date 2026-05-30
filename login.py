from tkinter import *
from tkinter import ttk
from PIL import Image,ImageTk  #pip install pillow 
from tkinter import messagebox
import mysql.connector
import re
import hashlib
from hotel import HotelManagementSystem

def main():
   win=Tk()
   app=Login_Window(win)
   win.mainloop()


class Login_Window:
    def __init__ (self, root):
        self.root=root
        self.root.title("Login")
        self.root.geometry("1550x800+0+0")
        self.var_email = StringVar()
        self.var_pass = StringVar()

        self.bg=ImageTk.PhotoImage(file=r"C:\Users\lenovo\OneDrive\Pictures\hotel mana\hotel images\SDT_Zoom-Backgrounds_April-8_Windansea-1-logo-1.jpg")
        lbl_bg=Label(self.root,image=self.bg)
        lbl_bg.place(x=0,y=0,relwidth=1,relheight=1)

        frame=Frame(self.root,bg="black")
        frame.place(x=610,y=170,width=340,height=450)

        img1=Image.open(r"C:\Users\lenovo\OneDrive\Pictures\hotel mana\hotel images\LoginIconAppl.png")
        img1=img1.resize((100,100),Image.Resampling.LANCZOS)
        self.photoimage1=ImageTk.PhotoImage(img1)
        lblimg1=Label(image=self.photoimage1,bg="black",borderwidth=0)
        lblimg1.place(x=730,y=175,width=100,height=100)

        get_str = Label(frame, text="Get Started", font=("times new roman", 20, "bold"), fg="white", bg="black")
        get_str.place(x=95, y=100)

        # label
        username = lbl = Label(frame, text="Username", font=("times new roman", 15, "bold"), fg="white", bg="black")
        username.place(x=70, y=155)

        self.txtuser=ttk.Entry(frame,font=("times new roman", 15, "bold"))
        self.txtuser.place(x=40 , y=180 , width=270)
        
        password =lbl=Label(frame, text="Password" , font=("times new roman", 15, "bold"), fg="white", bg="black")
        password.place(x=70, y=225)

        self.txtpass=ttk.Entry(frame,font=("times new roman", 15, "bold"))
        self.txtpass.place(x=40 , y=250 , width=270)


        #==============Icon Images=================
        # Load and resize the first image (Login icon)
        img2 = Image.open(r"C:\Users\lenovo\OneDrive\Pictures\hotel mana\hotel images\LoginIconAppl.png")
        img2 = img2.resize((25, 25), Image.Resampling.LANCZOS)
        self.photoimage2 = ImageTk.PhotoImage(img2)
        lblimg2 = Label(image=self.photoimage2, bg="black", borderwidth=0)
        lblimg2.place(x=650, y=323, width=25, height=25)
        # Load and resize the second image (Lock icon)
        img3 = Image.open(r"C:\Users\lenovo\OneDrive\Pictures\hotel mana\hotel images\lock-512.png")
        img3 = img3.resize((25, 25), Image.Resampling.LANCZOS)
        self.photoimage3 = ImageTk.PhotoImage(img3)
        lblimg3 = Label(image=self.photoimage3, bg="black", borderwidth=0)
        lblimg3.place(x=650, y=395, width=25, height=25)

        # Login button
        loginbtn=Button(frame,command=self.login_12,text="login",borderwidth=3,font=("times new roman", 15, "bold"),bd=3,relief=RAISED,cursor="hand2",fg="white",bg="red",activeforeground="white",activebackground="red")
        loginbtn.place(x=110,y=300,width=120,height=35)

        #register button
        registerbtn=Button(frame,text="New User Register",command=self.register_window,font=("times new roman", 10, "bold"),borderwidth=0,relief=RIDGE,fg="white",bg="black",activeforeground="white",activebackground="black")
        registerbtn.place(x=15,y=350,width=160)

        # forget password
        registerbtn=Button(frame,text="Forget Password",command=self.forget_pass,font=("times new roman", 10, "bold"),borderwidth=0,relief=RIDGE,fg="white",bg="black",activeforeground="white",activebackground="black")
        registerbtn.place(x=10,y=370,width=160)
    
    def register_window(self):
       self.new_window=Toplevel(self.root)
       self.app=Register(self.new_window)


    def login_12(self):
       email = self.txtuser.get()
       password = self.txtpass.get()
       if email == "" or password == "":
          messagebox.showerror("Error", "All Fields Required")
       elif email == "kapu" and password == "ashu":
          messagebox.showinfo("Success", "Welcome To The Hotel")
       else:
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="Vidushi", database="mydata")
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM register WHERE email=%s AND password=%s", (email, password))
            row = cursor.fetchone()

            if row is None:
                messagebox.showerror("Error", "Invalid username & password")
            else:
                open_main = messagebox.askyesno("Access", "Access only admin")
                if open_main:
                    self.new_window = Toplevel(self.root)
                    self.app = HotelManagementSystem(self.new_window)

        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")
        finally:
            if conn.is_connected():
                conn.close()

    #=============reset password==============
    def reset_pass(self):
       if self.combo_security_Q.get() == "Select":
          messagebox.showerror("Error", "Please select a security question",parent=self.root2)
       elif self.txt_security.get() == "":
          messagebox.showerror("Error", "Please enter the answer",parent=self.root2)
       elif self.txt_newpass.get() == "":
          messagebox.showerror("Error", "Please enter the new password",parent=self.root2)
       else:
        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="Vidushi",
                database="mydata"
            )
            cursor = conn.cursor()
            query = "SELECT * FROM register WHERE email=%s AND securityQ=%s AND securityA=%s"
            values = (
                self.txtuser.get(),
                self.combo_security_Q.get(),
                self.txt_security.get()  # FIXED: was passing widget instead of value
            )
            cursor.execute(query, values)
            row = cursor.fetchone()

            if row is None:
                messagebox.showerror("Error", "Please enter the correct answer",parent=self.root2)
            else:
                update_query = "UPDATE register SET password=%s WHERE email=%s"
                update_values = (
                    self.txt_newpass.get(),
                    self.txtuser.get()
                )
                cursor.execute(update_query, update_values)
                conn.commit()
                messagebox.showinfo("Info", "Your password has been reset. Please login with the new password.",parent=self.root2)
                self.root2.destroy()

        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}",parent=self.root2)
        finally:
            if conn.is_connected():
                cursor.close()
                conn.close()
         



    #=================forget password window==========================
    def forget_pass(self):
       if self.txtuser.get() == "":
          messagebox.showerror("Error", "Please enter the email address to reset password")
       else:
        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="Vidushi",
                database="mydata"
            )
            cursor = conn.cursor()
            query = "SELECT * FROM register WHERE email=%s"
            value = (self.txtuser.get(),)
            cursor.execute(query, value)
            row = cursor.fetchone()

            if row is None:
                messagebox.showerror("Error", "Please enter a valid email address")
            else:
                conn.close()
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
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")

    def hotel(self):
        self.new_window=Toplevel(self.root)
        self.app=HotelManagementSystem( self.new_window)







class Register:
    def return_login(self):
       self.root.destroy()

    def __init__(self,root):
        self.root=root
        self.root.title("register")
        self.root.geometry("1550x800+0+0")

        #===============variable==============
        self.var_fname=StringVar()
        self.var_lname=StringVar()
        self.var_contact=StringVar()
        self.var_email=StringVar()
        self.var_SecurityQ=StringVar()
        self.var_SecurityA=StringVar()
        self.var_pass=StringVar()
        self.var_confpass=StringVar()

        #=============bg Image=============
        self.bg=ImageTk.PhotoImage(file=r"C:\Users\lenovo\OneDrive\Pictures\hotel mana\hotel images\0-3450_3d-nature-wallpaper-hd-1080p-free-download-new.jpg")
        lbl_bg=Label(self.root,image=self.bg)
        lbl_bg.place(x=0,y=0,relwidth=1,relheight=1)

        #==================left Image=============
        self.bg1=ImageTk.PhotoImage(file=r"C:\Users\lenovo\OneDrive\Pictures\hotel mana\hotel images\thought-good-morning-messages-LoveSove.jpg")
        lbl_bg1=Label(self.root,image=self.bg1)
        lbl_bg1.place(x=50,y=100,width=470,height=550)


        frame=Frame(self.root,bg="white")
        frame.place(x=520,y=100,width=800,height=550)


        #=========main frame=========

        Register_lbl = Label(frame, text="REGISTER HERE", font=("times new roman", 25, "bold"), fg="darkgreen", bg="white")
        Register_lbl.place(x=20, y=20)


        #===============label and entry================

        #==============row1

        fname=Label(frame,text="First Name",font=("times new roman", 15, "bold"),fg="black", bg="white")
        fname.place(x=50,y=100)

        fname_entry=ttk.Entry(frame,textvariable=self.var_fname,font=("times new roman", 15, "bold"))
        fname_entry.place(x=50 , y=130 , width=250)

        l_name=Label(frame,text="Last Name",font=("times new roman", 15, "bold"),fg="black", bg="white")
        l_name.place(x=370,y=100)

        self.txt_lname=ttk.Entry(frame,textvariable=self.var_lname,font=("times new roman", 15, "bold"))
        self.txt_lname.place(x=370 , y=130 , width=250)

        #==============row2

        contact=Label(frame,text="Contact No.",font=("times new roman", 15, "bold"),fg="black", bg="white")
        contact.place(x=50,y=170)

        self.txt_contact=ttk.Entry(frame,textvariable=self.var_contact,font=("times new roman", 15, "bold"))
        self.txt_contact.place(x=50 , y=200 , width=250)

        email=Label(frame,text="Email",font=("times new roman", 15, "bold"),fg="black", bg="white")
        email.place(x=370,y=170)

        self.txt_email=ttk.Entry(frame,textvariable=self.var_email,font=("times new roman", 15, "bold"))
        self.txt_email.place(x=370 , y=200 , width=250)



        #==============row3

        security_Q = Label(frame, text="Select Security Question", font=("times new roman", 15, "bold"), fg="black", bg="white")
        security_Q.place(x=50, y=240)

        self.combo_security_Q = ttk.Combobox(frame, textvariable=self.var_SecurityQ,font=("times new roman", 15, "bold"), state="readonly")
        self.combo_security_Q["values"] = ("Select", "Your Birth Place", "Your Bestfriend Name", "Your Pet Name", "Your Girlfriend Name")
        self.combo_security_Q.current(0)  # Sets default selection to "Select"
        self.combo_security_Q.place(x=50, y=270, width=250)

        security_A=Label(frame,text="Security Answer",font=("times new roman", 15, "bold"),fg="black", bg="white")
        security_A.place(x=370,y=240)

        self.txt_security=ttk.Entry(frame,textvariable=self.var_SecurityA,font=("times new roman", 15, "bold"))
        self.txt_security.place(x=370 , y=270 , width=250)

        #==============row4

        pswd=Label(frame,text="Password",font=("times new roman", 15, "bold"),fg="black", bg="white")
        pswd.place(x=50,y=310)

        self.txt_pswd=ttk.Entry(frame,textvariable=self.var_pass,font=("times new roman", 15, "bold"))
        self.txt_pswd.place(x=50 , y=340 , width=250)

        confirm_pswd=Label(frame,text="Confirm Password",font=("times new roman", 15, "bold"),fg="black", bg="white")
        confirm_pswd.place(x=370,y=310)

        self.txt_confirm_pswd=ttk.Entry(frame,textvariable=self.var_confpass,font=("times new roman", 15, "bold"))
        self.txt_confirm_pswd.place(x=370 , y=340 , width=250)


        #=============Check Button==============

        self.var_check=IntVar()  
        checkbtn=Checkbutton(frame,variable=self.var_check,text="I Agree The Terms & Cinditions",font=("times new roman", 12, "bold"),onvalue=1,offvalue=0)
        checkbtn.place(x=50,y=380)

       #=============Buttons=============
       # Register Button
        img = Image.open(r"C:\Users\lenovo\OneDrive\Pictures\hotel mana\hotel images\register-now-button1.jpg")
        img = img.resize((300, 50), Image.Resampling.LANCZOS)  # Match button width
        self.photoimage = ImageTk.PhotoImage(img)
        b1 = Button(frame, image=self.photoimage, command=self.register_data, borderwidth=0, cursor="hand2")
        b1.place(x=10, y=420, width=300, height=50)

        # Login Button
        img1 = Image.open(r"C:\Users\lenovo\OneDrive\Pictures\hotel mana\hotel images\loginpng.png")
        img1 = img1.resize((300, 50), Image.Resampling.LANCZOS)  # Match button width
        self.photoimage1 = ImageTk.PhotoImage(img1)
        b2 = Button(frame, image=self.photoimage1,command=self.return_login, borderwidth=0, cursor="hand2")
        b2.place(x=330, y=420, width=300, height=50)




    
    def register_data(self):
    # Basic input validation
          if self.var_fname.get() == "" or self.var_email.get() == "" or self.var_SecurityQ.get() == "Select":
            messagebox.showerror("Error", "All fields are required")
            return

          if self.var_pass.get() != self.var_confpass.get():
            messagebox.showerror("Error", "Password and Confirm Password must match")
            return

        # Optional: Email format check
          email_pattern = r"[^@]+@[^@]+\.[^@]+"
          if not re.match(email_pattern, self.var_email.get()):
            messagebox.showerror("Error", "Invalid email format")
            return

        # Optional: Password strength check
          if len(self.var_pass.get()) < 6:
            messagebox.showerror("Error", "Password must be at least 6 characters")
            return

        # Optional: Hash password before storing 
          hashed_password = hashlib.sha256(self.var_pass.get().encode()).hexdigest()

        # Example: Print or save data
          print("First Name:", self.var_fname.get())
          print("Email:", self.var_email.get())
          print("Security Question:", self.var_SecurityQ.get())
          print("Security Answer:", self.var_SecurityA.get())
          print("Password (hashed):", hashed_password)

          messagebox.showinfo("Success", "Registration successful!")
          try:
             conn = mysql.connector.connect(host="localhost",user="root",password="Vidushi",database="mydata")
             cursor = conn.cursor()
          except Exception as e:
             messagebox.showerror("Database Error", f"Connection failed: {str(e)}")
             return
          cursor.execute("SELECT * FROM register WHERE email=%s", (self.var_email.get(),))
          row = cursor.fetchone()
          if row:
             messagebox.showerror("Error", "register already exists with this email")
             return
          cursor.execute("""INSERT INTO register (fname, email, securityQ, securityA, password)VALUES (%s, %s, %s, %s, %s)""", (
             self.var_fname.get(),
             self.var_email.get(),
             self.var_SecurityQ.get(),
             self.var_SecurityA.get(),
             hashed_password  # from earlier hashing step  
             ))
          conn.commit()
          messagebox.showinfo("Success", "Registration successful!")
          cursor.execute(""" CREATE TABLE IF NOT EXISTS register (id INT AUTO_INCREMENT PRIMARY KEY,
            fname VARCHAR(100),
            email VARCHAR(100) UNIQUE,
            securityQ VARCHAR(100),
            securityA VARCHAR(100),
            password VARCHAR(256)
            )""")
          self.var_fname.set("")
          self.var_email.set("")
          self.var_SecurityQ.set("Select")
          self.var_SecurityA.set("")
          self.var_pass.set("")
          self.var_confpass.set("")
          conn.close()


          

if __name__ == "__main__":
    main()

