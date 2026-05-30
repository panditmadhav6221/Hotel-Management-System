from tkinter import *
from tkinter import ttk
from PIL import Image,ImageTk #pip install pillow 
from tkinter import messagebox
import mysql.connector
import re
import hashlib

class Register:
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
        b2 = Button(frame, image=self.photoimage1, borderwidth=0, cursor="hand2")
        b2.place(x=330, y=420, width=300, height=50)



        #============function dreclaration==========

    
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
    root=Tk()
    app=Register(root)
    root.mainloop()