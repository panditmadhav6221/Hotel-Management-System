from tkinter import*
from PIL import Image,ImageTk  #pip install pillow
from tkinter import ttk
import random
from time import strptime
from datetime import datetime
import mysql.connector
from tkinter import messagebox


class roombooking:
    def __init__(self,root):
        self.root=root
        self.root.title("Hotel Management System")
        self.root.geometry("1295x550+230+220")
    



        # ========================variables========================
        self.var__ref=StringVar()
        x=random.randint(1000,9999)
        self.var__ref.set(str(x))

        self.var_roomno=StringVar()
        self.var_roomtype=StringVar()
        self.var_contact=StringVar()
        self.var_checkin=StringVar()
        self.var_checkout=StringVar()
        self.var_roomavailable=StringVar()
        self.var_meal=StringVar()
        self.var_noofdays=StringVar()
        self.var_paidtax=StringVar()
        self.var_actualtotal=StringVar()
        self.var_total=StringVar()



        # ========================title=============================
        lbl_title=Label(self.root,text="ROOM BOOKING DETAILS",font=("times new roman",18,"bold"),bg="black",fg="gold",bd=4,relief=RIDGE) 
        lbl_title.place(x=0,y=0,width=1295,height=50)



        # ========================logo===========================
        img2= Image.open(r"C:\Users\lenovo\OneDrive\Pictures\hotel mana\hotel images\logohotel.png")
        img2= img2.resize((100,40),Image.Resampling.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)
        lblimg=Label(self.root,image=self.photoimg2,bd=0,relief=RIDGE)
        lblimg.place(x=5,y=2,width=100,height=40)


        img3 = Image.open(r"C:\Users\lenovo\OneDrive\Pictures\hotel mana\hotel images\bed.jpg")
        img3 = img3.resize((520,200), Image.Resampling.LANCZOS)

        self.photoimg3 = ImageTk.PhotoImage(img3)

        lblimg = Label(self.root, image=self.photoimg3, bd=0, relief=RIDGE)
        lblimg.place(x=760, y=55, width=520, height=200)


        # ====================== label frame ====================
        labelframeleft=LabelFrame(self.root,bd=2,relief=RIDGE,text="Roombooking details",font=("times new roman",12,"bold"),padx=2) 
        labelframeleft.place(x=5,y=50,width=425,height=490)

        #======================= labels and entries=========================
        # customer contact
        lbl_cust_contact=Label(labelframeleft,text="Customer contact :",font=("arial",13,"bold"),padx=2,pady=6)
        lbl_cust_contact.grid(row=0,column=0,sticky=W)


        enty_contact= ttk.Entry(labelframeleft,font=("arial",13,"bold"),textvariable=self.var_contact,width=20)
        enty_contact.grid(row=0,column=1,sticky=W)

        # featch data button
        btnfeatchdata=Button(labelframeleft,text="Fetch Data",command=self.fetch_contact,font=("arial",8,"bold"),bg="black",fg="gold",width=8)
        btnfeatchdata.place(x=347,y=4)


        # Check_in Date
        check_in_date=Label(labelframeleft, font=("arial",12,"bold"),text="Check_in Date:",padx=2,pady=6)
        check_in_date.grid(row=1,column=0,sticky=W)
        txtcheck_in_date=ttk.Entry(labelframeleft ,textvariable=self.var_checkin,font=("arial", 13, "bold"), width=29)
        txtcheck_in_date.grid(row=1,column=1,sticky=W)

        # Check_out Date 
        lbl_check_out=Label(labelframeleft,font=("arial",12,"bold"),text="Check_out Date", padx=2, pady=6)
        lbl_check_out.grid(row=2,column=0,sticky=W)
        txtlbl_check_out=ttk.Entry(labelframeleft,textvariable=self.var_checkout,font=("arial",13,"bold"), width=29)
        txtlbl_check_out.grid(row=2,column=1,sticky=W)

        # Room Type
        label_RoomType=Label(labelframeleft,font=("arial",12,"bold"),text="Room Type:", padx=2, pady=6)
        label_RoomType.grid(row=3,column=0,sticky=W)
        conn=mysql.connector.connect(host="localhost",username="root",password="Vidushi",database="mydata")
        cursor=conn.cursor()
        cursor.execute("SELECT roomtype FROM details")
        ide = cursor.fetchall()

        combo_RoomType=ttk.Combobox(labelframeleft,font=("arial",12,"bold"),textvariable=self.var_roomtype,width=27,state="read only")
        combo_RoomType["value"]=ide
        combo_RoomType.current(0)
        combo_RoomType.grid(row=3,column=1,sticky=W)
       # Available Room 
        lblRoomavailabe=Label(labelframeleft,font=("arial",12,"bold"),text="Available Room:", padx=2, pady=6)
        lblRoomavailabe.grid(row=4,column=0,sticky=W)
        #txtlblRoomavailabe=ttk.Entry(labelframeleft,font=("arial",13,"bold"),textvariable=self.var_roomavailable, width=29)
        #txtlblRoomavailabe.grid(row=4,column=1,sticky=W)

        conn=mysql.connector.connect(host="localhost",username="root",password="Vidushi",database="mydata")
        cursor=conn.cursor()
        cursor.execute("SELECT roomno FROM details")
        rows = cursor.fetchall()



        combo_RoomNo=ttk.Combobox(labelframeleft,font=("arial",12,"bold"),textvariable=self.var_roomavailable,width=27,state="read only")
        combo_RoomNo["value"]=rows
        combo_RoomNo.current(0)
        combo_RoomNo.grid(row=4,column=1,sticky=W)

        # Meal
        lblMeal=Label(labelframeleft,font=("arial",12,"bold"),text="Meal:",padx=2,pady=6)
        lblMeal.grid(row=5,column=0,sticky=W)
        txtMeal=ttk.Entry(labelframeleft,font=("arial",13,"bold"),textvariable=self.var_meal, width=29)
        txtMeal.grid(row=5,column=1,sticky=W)

        # No of Days
        lblNoOfDays=Label(labelframeleft,font=("arial",12,"bold"),text="No Of Days:", padx=2, pady=6)
        lblNoOfDays.grid(row=6,column=0,sticky=W)
        txtNoOfDays=ttk.Entry(labelframeleft,font=("arial",13,"bold"),textvariable=self.var_noofdays, width=29)
        txtNoOfDays.grid(row=6,column=1,sticky=W)

        # Paid Tax
        lblNoOfDays=Label(labelframeleft,font=("arial",12,"bold"),text="Paid Tax:", padx=2, pady=6)
        lblNoOfDays.grid(row=7,column=0,sticky=W)
        txtNoOfDays=ttk.Entry(labelframeleft,font=("arial",13,"bold"),textvariable=self.var_paidtax, width=29)
        txtNoOfDays.grid(row=7,column=1,sticky=W)
        
        # Sub Total
        lblNoOfDays=Label(labelframeleft,font=("arial",12,"bold"),text="Sub Total:", padx=2, pady=6)
        lblNoOfDays.grid(row=8,column=0,sticky=W)
        txtNoOfDays=ttk.Entry(labelframeleft,font=("arial",13,"bold"),textvariable=self.var_actualtotal, width=29)
        txtNoOfDays.grid(row=8,column=1,sticky=W)
        
        # total cost
        lblIdNumber=Label(labelframeleft,font=("arial",12,"bold"),text="Total Cost:",padx=2, pady=6)
        lblIdNumber.grid(row=9,column=0,sticky=W)
        txtIdNmber=ttk.Entry(labelframeleft,font=("arial",13,"bold"),textvariable=self.var_total,width=29)
        txtIdNmber.grid(row=9,column=1,sticky=W) 

        #==================Bill Button====================
        btn_Add=Button(labelframeleft,text="Bill",command=self.Total,font=("arial",12,"bold"),bg="black",fg="gold",width=10)
        btn_Add.grid(row=10,column=0,padx=1,sticky=W)



          # ===========================btns================================
        btn__frame=Frame(labelframeleft,bd=2,relief=RIDGE)
        btn__frame.place(x=0,y=400,width=412,height=40)

        btn_Add=Button(btn__frame,text="Add",command=self.add__data,font=("arial",12,"bold"),bg="black",fg="gold",width=9)
        btn_Add.grid(row=0,column=0,padx=1)

        btnUpdate=Button(btn__frame,text="Update",command=self.update,font=("arial",12,"bold"),bg="black",fg="gold",width=9)
        btnUpdate.grid(row=0,column=1,padx=1)

        btnDelete=Button(btn__frame,text="Delete",command=self.Delete,font=("arial",12,"bold"),bg="black",fg="gold",width=9)
        btnDelete.grid(row=0,column=2,padx=1)

        btnReset=Button(btn__frame,text="Reset",command=self.reset,font=("arial",12,"bold"),bg="black",fg="gold",width=9)
        btnReset.grid(row=0,column=3,padx=1)

        #====================Right Side Image===================
        img3= Image.open(r"C:\Users\lenovo\OneDrive\Pictures\hotel mana\hotel images\bed.jpg")
        img3= img3.resize((520,200),Image.Resampling.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)
        lblimg=Label(self.root,image=self.photoimg2,bd=0,relief=RIDGE)
        lblimg.place(x=760,y=55,width=520,height=200)

        # ======================== tabel frames search system ==================================

        Table__frame=LabelFrame(self.root,bd=2,relief=RIDGE,text="VIEW DETAILS AND SEARCH SYSTEM",font=("times new roman",12,"bold"),padx=2) 
        Table__frame.place(x=435,y=280,width=860,height=260)

        lblSearchBy=Label(Table__frame,font=("arial",12,"bold"),text="SEARCH BY:",bg="red",fg="white")
        lblSearchBy.grid(row=0,column=0,sticky=W,padx=2)

        self.search__var=StringVar()
        combo_Search=ttk.Combobox(Table__frame,font=("arial",12,"bold"),width=24,state="read only")
        combo_Search["value"]=("Contact","Room")
        combo_Search.current(0)
        combo_Search.grid(row=0,column=1,padx=2)

        self.txt__search=StringVar()
        txtSearch=ttk.Entry(Table__frame,font=("arial",13,"bold"),width=24)
        txtSearch.grid(row=0,column=2,padx=2) 

        btnSearch=Button(Table__frame,text="Search",font=("arial",11,"bold"),bg="blue",fg="white",width=10)
        btnSearch.grid(row=0,column=3,padx=1)

        btnShowAll=Button(Table__frame,text="Show All",font=("arial",11,"bold"),bg="blue",fg="White",width=10)
        btnShowAll.grid(row=0,column=4,padx=1)

        # ===================== show data table ===================
        
        details_table=Frame(Table__frame,bd=2,relief=RIDGE)
        details_table.place(x=0,y=50,width=860,height=180)

        scroll_x=ttk.Scrollbar(details_table,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(details_table,orient=VERTICAL)

        self.room_Table=ttk.Treeview(details_table,column=("contact","checkin","checkout","roomtype","roomavailable","meal",
                                              "noofdays"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)

        scroll_x.config(command=self.room_Table.xview)
        scroll_y.config(command=self.room_Table.yview)

        self.room_Table.heading("contact",text="Contact")
        self.room_Table.heading("checkin", text="Check-in")
        self.room_Table.heading("checkout", text="Check-out")
        self.room_Table.heading("roomtype", text="Room Type")
        self.room_Table.heading("roomavailable", text="Room Available")
        self.room_Table.heading("meal", text="Meal")
        self.room_Table.heading("noofdays", text="No-Of-Days")
        

        self.room_Table["show"]="headings"

        self.room_Table.column("contact",width=100)
        self.room_Table.column("checkin",width=100)
        self.room_Table.column("checkout",width=100)
        self.room_Table.column("roomtype",width=100)
        self.room_Table.column("roomavailable",width=100)
        self.room_Table.column("meal",width=100)
        self.room_Table.column("noofdays",width=100)
        

        self.room_Table.pack(fill=BOTH,expand=1)
        self.room_Table.bind("<ButtonRelease-1>",self.get_cursor)
        self.fetch_data()

    #==============add Data===============   
    def add__data(self):
        if self.var_contact.get() == "" or self.var_checkin.get() == "":
            messagebox.showerror("Error", "All fields are required")
        else:
            try:
                conn=mysql.connector.connect(host="localhost",username="root",password="Vidushi",database="mydata")
                cursor=conn.cursor()
                cursor.execute("""INSERT INTO room ( roomtype, contact, checkin, checkout, roomavailable, meal, noofdays)VALUES ( %s, %s, %s, %s, %s, %s, %s)""", (
                    self.var_roomtype.get(),
                    self.var_contact.get(),
                    self.var_checkin.get(),
                    self.var_checkout.get(),
                    self.var_roomavailable.get(),
                    self.var_meal.get(),
                    self.var_noofdays.get()))
                conn.commit()
                self.fetch_data()
                messagebox.showinfo("Success", "Room Booked", parent=self.root)
            except Exception as e:
                messagebox.showerror("Database Error", f"Error due to: {str(e)}", parent=self.root)


#======Fetch Data==================
    def fetch_data(self):
        try:
            conn=mysql.connector.connect(host="localhost",username="root",password="Vidushi",database="mydata")
            cursor=conn.cursor()
            cursor.execute("SELECT * FROM room")
            rows = cursor.fetchall()
            if len(rows)!=0:
                self.room_Table.delete(*self.room_Table.get_children())
                for i in rows:
                    self.room_Table.insert("", "end", values=i)
        except Exception as e:
            messagebox.showerror("Database Error", f"Error fetching data: {e}", parent=self.root)

#=============Get Cursor================
    def get_cursor(self, event=""):
        # Safely get the currently selected row
        try:
            cursor__row = self.room_Table.focus()
            if not cursor__row:
                return
            content = self.room_Table.item(cursor__row)
            row = content.get("values", [])
            if not row:
                return

            # ensure indices exist before setting
            self.var_contact.set(row[0])
            self.var_checkin.set(row[1])
            self.var_checkout.set(row[2])
            self.var_roomtype.set(row[3])
            self.var_roomavailable.set(row[4])
            self.var_meal.set(row[5])
            self.var_noofdays.set(row[6])                         
        except Exception as e:
            messagebox.showerror("Selection Error", "Error reading selected row: {e}", parent=self.root)

    # Placeholder implementations for update/delete/reset/search - implement as needed
    def update_data(self):
        messagebox.showinfo("Info", "Update function not implemented yet", parent=self.root)

    #==========Update================
    def update(self):
        if self.var_contact.get() == "":
            messagebox.showerror("Error", "Please enter mobile number", parent=self.root)
        else:
            conn = mysql.connector.connect(host="localhost",username="root",password="Vidushi",database="mydata")
            cursor = conn.cursor()
            cursor.execute("""UPDATE room SET checkin=%s, checkout=%s, roomtype=%s, roomavailable=%s, meal=%s, noofdays=%s WHERE contact=%s""", (
                self.var_checkin.get(),
                self.var_checkout.get(),
                self.var_roomtype.get(),  # ✅ FIXED: added .get()
                self.var_roomavailable.get(),
                self.var_meal.get(),
                self.var_noofdays.get(),
                self.var_contact.get()))
            conn.commit()
            self.fetch_data()  # ✅ Make sure self.room_Table is defined before this is called
            conn.close()
            messagebox.showinfo("Update", "Room details have been updated successfully")
    
    #======================Delete============
    def Delete(self):
        Delete=messagebox.askyesno("Hotel Management System","do you want delete this room",parent=self.root) 
        if Delete>0: 
            conn=mysql.connector.connect(host="localhost",username="root",password="Vidushi",database="mydata") 
            cursor=conn.cursor()
            query="delete from room where contact=%s"
            value=(self.var_contact.get(),)
            cursor.execute(query,value)
        else:
            if not Delete: 
                return 
        conn.commit() 
        self.fetch_data() 
        conn.close()
    
    #==================reset==============
    def reset(self):
        self.var_contact.set("")
        self.var_checkin.set("")
        self.var_checkout.set("")
        self.var_roomtype.set("")
        self.var_roomavailable.set("")
        self.var_meal.set("")
        self.var_noofdays.set("")
        
        x = random.randint(1000, 9999)
        self.var__ref.set(str(x))
         
    def search(self):
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Vidushi",  # ✅ Corrected indentation and spelling
            database="mydata"
            )
        cursor = conn.cursor()
        search_column = self.search__var.get()
        search_value = self.txt__search.get()
        # ✅ Validate column name to prevent SQL injection
        allowed_columns = ["contact", "room"]  # Update based on your actual table schema
        if search_column not in allowed_columns:
            messagebox.showerror("Error", "Invalid search column", parent=self.root)
            conn.close()
            return
        query = f"SELECT * FROM room WHERE {search_column} LIKE %s"
        cursor.execute(query, (f"%{search_value}%",))
        rows = cursor.fetchall()
        
        if rows:
            self.room_Table.delete(*self.room_Table.get_children())
            for row in rows:
                self.room_Table.insert("", END, values=row)
                conn.commit()
                conn.close()


    

    def fetch_contact(self):
        if self.var_contact.get()=="":
            messagebox.showerror("Error","Please Enter Contact Number")
        else:
            conn=mysql.connector.connect(host="localhost",username="root",password="Vidushi",database="mydata")
            cursor=conn.cursor()
            query=("select name from customer where Mobile=%s")
            value=(self.var_contact.get(),)
            cursor.execute(query,value)
            row=cursor.fetchone()

            if row==None :
                messagebox.showerror("Error","This no is not found",parent=self.root)
            else:
                conn.commit()
                conn.close()


                showDataframe=Frame(self.root,bd=4,relief=RIDGE,padx=2)
                showDataframe.place(x=455,y=55,width=300,height=180)
                                    
                                    
            
                lblName=Label(showDataframe,text="Name:",font=("arial",12,"bold"))
                lblName.place(x=0,y=0)

                lbl=Label(showDataframe,text=row,font=("arial",12,"bold"))
                lbl.place(x=90,y=0)

                #=====================Gender=======================
                conn=mysql.connector.connect(host="localhost",username="root",password="Vidushi",database="mydata")
                cursor=conn.cursor()
                query=("select Gender from customer where Mobile=%s")
                value=(self.var_contact.get(),)
                cursor.execute(query,value)
                row=cursor.fetchone()

                lblgender=Label(showDataframe,text="Gender:",font=("arial",12,"bold"))
                lblgender.place(x=0,y=30)

                lbl=Label(showDataframe,text=row,font=("arial",12,"bold"))
                lbl.place(x=90,y=30)
        
                #===============Email========================

                conn=mysql.connector.connect(host="localhost",username="root",password="Vidushi",database="mydata")
                cursor=conn.cursor()
                query=("select Email from customer where Mobile=%s")
                value=(self.var_contact.get(),)
                cursor.execute(query,value)
                row=cursor.fetchone()

                lblEmail=Label(showDataframe,text="E-mail:",font=("arial",12,"bold"))
                lblEmail.place(x=0,y=60)

                lbl=Label(showDataframe,text=row,font=("arial",12,"bold"))
                lbl.place(x=90,y=30)

                #===============Email========================

                conn=mysql.connector.connect(host="localhost",username="root",password="Vidushi",database="mydata")
                cursor=conn.cursor()
                query=("select Email from customer where Mobile=%s")
                value=(self.var_contact.get(),)
                cursor.execute(query,value)
                row=cursor.fetchone()

                lblEmail=Label(showDataframe,text="E-mail:",font=("arial",12,"bold"))
                lblEmail.place(x=0,y=60)

                lbl=Label(showDataframe,text=row,font=("arial",12,"bold"))
                lbl.place(x=90,y=60)

                #===============Address========================

                conn=mysql.connector.connect(host="localhost",username="root",password="Vidushi",database="mydata")
                cursor=conn.cursor()
                query=("select Address from customer where Mobile=%s")
                value=(self.var_contact.get(),)
                cursor.execute(query,value)
                row=cursor.fetchone()

                lbladdress=Label(showDataframe,text="Address:",font=("arial",12,"bold"))
                lbladdress.place(x=0,y=90)

                lbl=Label(showDataframe,text=row,font=("arial",12,"bold"))
                lbl.place(x=90,y=90)


                #===============Nationality========================

                conn=mysql.connector.connect(host="localhost",username="root",password="Vidushi",database="mydata")
                cursor=conn.cursor()
                query=("select Nationality from customer where Mobile=%s")
                value=(self.var_contact.get(),)
                cursor.execute(query,value)
                row=cursor.fetchone()

                lblEmail=Label(showDataframe,text="Nationality:",font=("arial",12,"bold"))
                lblEmail.place(x=0,y=120)

                lbl=Label(showDataframe,text=row,font=("arial",12,"bold"))
                lbl.place(x=90,y=120)

    def Total(self):
        try:
            indate = self.var_checkin.get()
            outdate = self.var_checkout.get()
            indate = datetime.strptime(indate, "%d/%m/%Y").date()
            outdate = datetime.strptime(outdate, "%d/%m/%Y").date()
            self.var_noofdays.set(abs((outdate - indate).days))
            if self.var_meal.get() == "Breakfast" and self.var_roomtype.get() == "Luxury":
                meal_cost = 800.0
                room_cost = 700.0
                no_of_days = float(self.var_noofdays.get())
                daily_total = meal_cost + room_cost
                total_cost = no_of_days * daily_total
                tax = "Rs." + "%.2f" % (total_cost * 0.1)
                subtotal = "Rs." + "%.2f" % total_cost
                grand_total = "Rs." + "%.2f" % (total_cost + total_cost * 0.1)
                self.var_paidtax.set(tax)
                self.var_actualtotal.set(subtotal)
                self.var_total.set(grand_total)
            elif self.var_meal.get() == "Breakfast" and self.var_roomtype.get() == "Duplex":
                meal_cost = 500.0
                room_cost = 700.0
                no_of_days = float(self.var_noofdays.get())
                daily_total = meal_cost + room_cost
                total_cost = no_of_days * daily_total
                tax = "Rs." + "%.2f" % (total_cost * 0.1)
                subtotal = "Rs." + "%.2f" % total_cost
                grand_total = "Rs." + "%.2f" % (total_cost + total_cost * 0.1)
                self.var_paidtax.set(tax)
                self.var_actualtotal.set(subtotal)
                self.var_total.set(grand_total)
            elif self.var_meal.get() == "Breakfast" and self.var_roomtype.get() == "Single":
                meal_cost = 400.0
                room_cost = 700.0
                no_of_days = float(self.var_noofdays.get())
                daily_total = meal_cost + room_cost
                total_cost = no_of_days * daily_total
                tax = "Rs." + "%.2f" % (total_cost * 0.1)
                subtotal = "Rs." + "%.2f" % total_cost
                grand_total = "Rs." + "%.2f" % (total_cost + total_cost * 0.1)
                self.var_paidtax.set(tax)
                self.var_actualtotal.set(subtotal)
                self.var_total.set(grand_total)
            elif self.var_meal.get() == "Launch" and self.var_roomtype.get() == "Single":
                meal_cost = 400.0
                room_cost = 700.0
                no_of_days = float(self.var_noofdays.get())
                daily_total = meal_cost + room_cost
                total_cost = no_of_days * daily_total
                tax = "Rs." + "%.2f" % (total_cost * 0.1)
                subtotal = "Rs." + "%.2f" % total_cost
                grand_total = "Rs." + "%.2f" % (total_cost + total_cost * 0.1)
                self.var_paidtax.set(tax)
                self.var_actualtotal.set(subtotal)
                self.var_total.set(grand_total)
            elif self.var_meal.get() == "Launch" and self.var_roomtype.get() == "Duplex":
                meal_cost = 400.0
                room_cost = 700.0
                no_of_days = float(self.var_noofdays.get())
                daily_total = meal_cost + room_cost
                total_cost = no_of_days * daily_total
                tax = "Rs." + "%.2f" % (total_cost * 0.1)
                subtotal = "Rs." + "%.2f" % total_cost
                grand_total = "Rs." + "%.2f" % (total_cost + total_cost * 0.1)
                self.var_paidtax.set(tax)
                self.var_actualtotal.set(subtotal)
                self.var_total.set(grand_total)
            elif self.var_meal.get() == "Launch" and self.var_roomtype.get() == "Luxury":
                meal_cost = 400.0
                room_cost = 700.0
                no_of_days = float(self.var_noofdays.get())
                daily_total = meal_cost + room_cost
                total_cost = no_of_days * daily_total
                tax = "Rs." + "%.2f" % (total_cost * 0.1)
                subtotal = "Rs." + "%.2f" % total_cost
                grand_total = "Rs." + "%.2f" % (total_cost + total_cost * 0.1)
                self.var_paidtax.set(tax)
                self.var_actualtotal.set(subtotal)
                self.var_total.set(grand_total)
            elif self.var_meal.get() == "Dinner" and self.var_roomtype.get() == "Luxury":
                meal_cost = 400.0
                room_cost = 700.0
                no_of_days = float(self.var_noofdays.get())
                daily_total = meal_cost + room_cost
                total_cost = no_of_days * daily_total
                tax = "Rs." + "%.2f" % (total_cost * 0.1)
                subtotal = "Rs." + "%.2f" % total_cost
                grand_total = "Rs." + "%.2f" % (total_cost + total_cost * 0.1)
                self.var_paidtax.set(tax)
                self.var_actualtotal.set(subtotal)
                self.var_total.set(grand_total)
            elif self.var_meal.get() == "Launch" and self.var_roomtype.get() == "Duplex":
                meal_cost = 400.0
                room_cost = 700.0
                no_of_days = float(self.var_noofdays.get())
                daily_total = meal_cost + room_cost
                total_cost = no_of_days * daily_total
                tax = "Rs." + "%.2f" % (total_cost * 0.1)
                subtotal = "Rs." + "%.2f" % total_cost
                grand_total = "Rs." + "%.2f" % (total_cost + total_cost * 0.1)
                self.var_paidtax.set(tax)
                self.var_actualtotal.set(subtotal)
                self.var_total.set(grand_total)
            elif self.var_meal.get() == "Launch" and self.var_roomtype.get() == "Single":
                meal_cost = 400.0
                room_cost = 700.0
                no_of_days = float(self.var_noofdays.get())
                daily_total = meal_cost + room_cost
                total_cost = no_of_days * daily_total
                tax = "Rs." + "%.2f" % (total_cost * 0.1)
                subtotal = "Rs." + "%.2f" % total_cost
                grand_total = "Rs." + "%.2f" % (total_cost + total_cost * 0.1)
                self.var_paidtax.set(tax)
                self.var_actualtotal.set(subtotal)
                self.var_total.set(grand_total)
            else:
                messagebox.showwarning("Missing Info")
        except Exception as e:
            messagebox.showerror("Billing Error", f"Something went wrong:\n{e}")






if __name__ == "__main__":
    root=Tk()
    obj=roombooking(root)
    root.mainloop()