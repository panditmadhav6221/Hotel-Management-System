from tkinter import*
from PIL import Image,ImageTk  #pip install pillow
from tkinter import ttk
import random
from time import strptime
from datetime import datetime
import mysql.connector
from tkinter import messagebox


class detailsroom:
    def __init__(self,root):
        self.root=root
        self.root.title("Hotel Management System")
        self.root.geometry("1295x550+230+220")
        #self.fetch_data()

        # ========================title=============================
        lbl_title=Label(self.root,text="ROOM BOOKING DETAILS",font=("times new roman",18,"bold"),bg="black",fg="gold",bd=4,relief=RIDGE) 
        lbl_title.place(x=0,y=0,width=1295,height=50)



        # ========================logo===========================
        img2= Image.open(r"C:\Users\lenovo\OneDrive\Pictures\hotel mana\hotel images\logohotel.png")
        img2= img2.resize((100,40),Image.Resampling.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)
        lblimg=Label(self.root,image=self.photoimg2,bd=0,relief=RIDGE)
        lblimg.place(x=5,y=2,width=100,height=40)


        # ====================== label frame ====================
        labelframeleft=LabelFrame(self.root,bd=2,relief=RIDGE,text="New Room Add",font=("times new roman",12,"bold"),padx=2) 
        labelframeleft.place(x=5,y=50,width=540,height=350)

        #======================= labels and entries=========================
        # Floor
        lbl_floor=Label(labelframeleft,text="floor :",font=("arial",13,"bold"),padx=2,pady=6)
        lbl_floor.grid(row=0,column=0,sticky=W)

        self.var_floor=StringVar() 
        enty_contact= ttk.Entry(labelframeleft,textvariable=self.var_floor,font=("arial",13,"bold"),width=20)
        enty_contact.grid(row=0,column=1,sticky=W)

        # room no
        self.var_roomno=StringVar()
        lbl_roomno=Label(labelframeleft,font=("arial",12,"bold"),text="Room No", padx=2, pady=6)
        lbl_roomno.grid(row=1,column=0,sticky=W,padx=20)
        txtlbl_roomno=ttk.Entry(labelframeleft,textvariable=self.var_roomno,font=("arial",13,"bold"), width=29)
        txtlbl_roomno.grid(row=1,column=1,sticky=W)

        # Room Type
        label_RoomType=Label(labelframeleft,font=("arial",12,"bold"),text="Room Type:", padx=2, pady=6)
        label_RoomType.grid(row=2,column=0,sticky=W,padx=20)

        self.var_roomtype=StringVar()

        enty_RoomType= ttk.Entry(labelframeleft,textvariable=self.var_roomtype,font=("arial",13,"bold"),width=20)
        enty_RoomType.grid(row=2,column=1,sticky=W)

        # ===========================btns================================
        btn__frame=Frame(labelframeleft,bd=2,relief=RIDGE)
        btn__frame.place(x=0,y=200,width=412,height=40)

        btn_Add=Button(btn__frame,text="Add",command=self.add__data,font=("arial",12,"bold"),bg="black",fg="gold",width=9)
        btn_Add.grid(row=0,column=0,padx=1)

        btnUpdate=Button(btn__frame,text="Update",command=self.update,font=("arial",12,"bold"),bg="black",fg="gold",width=9)
        btnUpdate.grid(row=0,column=1,padx=1)

        btnDelete=Button(btn__frame,text="Delete",command=self.Delete,font=("arial",12,"bold"),bg="black",fg="gold",width=9)
        btnDelete.grid(row=0,column=2,padx=1)

        btnReset=Button(btn__frame,text="Reset",command=self.reset,font=("arial",12,"bold"),bg="black",fg="gold",width=9)
        btnReset.grid(row=0,column=3,padx=1)
        

        #============frame ==============
        Table__frame=LabelFrame(self.root,bd=2,relief=RIDGE,text="Show Room Details",font=("times new roman",12,"bold"),padx=2) 
        Table__frame.place(x=600,y=55,width=600,height=350)

        scroll_x=ttk.Scrollbar(Table__frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(Table__frame,orient=VERTICAL)

        self.room_Table=ttk.Treeview(Table__frame,column=("floor","roomno","roomtype"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)

        self.room_Table.heading("floor",text="Floor")
        self.room_Table.heading("roomno", text="Room No")
        self.room_Table.heading("roomtype", text="Room Type")

        self.room_Table["show"]="headings"

        self.room_Table.column("floor",width=100)
        self.room_Table.column("roomno",width=100)
        self.room_Table.column("roomtype",width=100)

        self.room_Table.pack(fill=BOTH,expand=1)
        self.room_Table.bind("<ButtonRelease-1>",self.get_cursor)
        self.fetch_data()

    #==============add Data===============   
    def add__data(self):
        if self.var_floor.get() == "" or self.var_roomtype.get() == "":
            messagebox.showerror("Error", "All fields are required")
        else:
            try:
                conn=mysql.connector.connect(host="localhost",username="root",password="Vidushi",database="mydata")
                cursor=conn.cursor()
                cursor.execute("""INSERT INTO details ( floor,roomno,roomtype)VALUES ( %s, %s, %s)""", (
                    self.var_floor.get(),
                    self.var_roomno.get(),
                    self.var_roomtype.get()))
                conn.commit()
                self.fetch_data()
                messagebox.showinfo("Success", "New Room Added Successfully", parent=self.root)
            except Exception as e:
                messagebox.showerror("Database Error", f"Error due to: {str(e)}", parent=self.root)

#======Fetch Data==================
    def fetch_data(self):
        try:
            conn=mysql.connector.connect(host="localhost",username="root",password="Vidushi",database="mydata")
            cursor=conn.cursor()
            cursor.execute("SELECT * FROM details")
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
            self.var_floor.set(row[0]),
            self.var_roomno.set(row[1]),
            self.var_roomtype.set(row[2])                        
        except Exception as e:
            messagebox.showerror("Selection Error", "Error reading selected row: {e}", parent=self.root)

    # Placeholder implementations for update/delete/reset/search - implement as needed
    def update_data(self):
        messagebox.showinfo("Info", "Update function not implemented yet", parent=self.root)

    #==========Update================
    def update(self):
        if self.var_floor.get() == "":
            messagebox.showerror("Error", "Please enter floor number", parent=self.root)
        else:

            try:

                conn = mysql.connector.connect(
                    host="localhost",
                    username="root",
                    password="Vidushi",
                    database="mydata")
                cursor = conn.cursor()
                cursor.execute("""UPDATE details SET floor=%s, roomno=%s, roomtype=%s WHERE roomno=%s""", (
                    self.var_floor.get(),
                    self.var_roomno.get(),
                    self.var_roomtype.get(),
                    self.var_roomno.get()  # This is the WHERE clause value
                    ))
                conn.commit()
                self.fetch_data()
                messagebox.showinfo("Update", "Room details have been updated successfully")
            except Exception as e:
                messagebox.showerror("Error", f"Update failed: {str(e)}", parent=self.root)
            finally:
                conn.close()
    
    #======================Delete============
    def Delete(self):
        Delete=messagebox.askyesno("Hotel Management System","do you want delete this room",parent=self.root) 
        if Delete>0: 
            conn=mysql.connector.connect(host="localhost",username="root",password="Vidushi",database="mydata") 
            cursor=conn.cursor()
            query="delete from details where roomno=%s"
            value=(self.var_roomno.get(),)
            cursor.execute(query,value)
        else:
            if not Delete: 
                return 
        conn.commit() 
        self.fetch_data() 
        conn.close()
    
    #==================reset==============
    def reset(self):
        self.var_floor.set("")
        self.var_roomno.set("")
        self.var_roomtype.set("")
        
        
        x = random.randint(1000, 9999)
        self.var_roomno.set(str(x))


if __name__ == "__main__":
    root=Tk()
    obj=detailsroom(root)
    root.mainloop()