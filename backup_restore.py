from tkinter import *
from tkinter import ttk, filedialog
from tkinter import messagebox
from config import get_connection
import csv
import os
from datetime import datetime


class BackupWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Backup & Restore")
        self.root.geometry("700x450+400+200")

        lbl_title = Label(self.root, text="BACKUP & RESTORE", font=("times new roman", 18, "bold"),
                          bg="black", fg="gold", bd=4, relief=RIDGE)
        lbl_title.pack(fill=X)

        backup_frame = LabelFrame(self.root, text="Export Data (Backup)", font=("times new roman", 13, "bold"),
                                  bd=2, relief=RIDGE, padx=20, pady=20)
        backup_frame.pack(fill=X, padx=10, pady=10)

        tables = ["customer", "room", "details", "staff", "payments", "room_service", "feedback", "checkin_log"]
        self.backup_vars = {}
        for i, table in enumerate(tables):
            var = BooleanVar(value=True)
            Checkbutton(backup_frame, text=table, variable=var, font=("arial", 11)).grid(row=i // 4, column=i % 4, padx=10, pady=5)
            self.backup_vars[table] = var

        Button(backup_frame, text="Export All to CSV Folder", command=self.export_all,
               font=("arial", 12, "bold"), bg="green", fg="white", width=25).grid(row=2, column=0, columnspan=4, pady=15)

        restore_frame = LabelFrame(self.root, text="Restore Data", font=("times new roman", 13, "bold"),
                                   bd=2, relief=RIDGE, padx=20, pady=10)
        restore_frame.pack(fill=X, padx=10, pady=5)

        Label(restore_frame, text="Select CSV to restore into 'customer' table:", font=("arial", 11)).pack(anchor=W)
        btn_frame = Frame(restore_frame)
        btn_frame.pack(fill=X, pady=10)

        self.lbl_file = Label(btn_frame, text="No file selected", font=("arial", 10), fg="gray")
        self.lbl_file.pack(side=LEFT, padx=5)
        Button(btn_frame, text="Browse CSV", command=self.browse_file, font=("arial", 10, "bold"),
               bg="black", fg="gold").pack(side=LEFT, padx=5)
        Button(btn_frame, text="Restore", command=self.restore_csv, font=("arial", 10, "bold"),
               bg="blue", fg="white").pack(side=LEFT, padx=5)

        self.selected_file = None

    def export_all(self):
        folder = filedialog.askdirectory(title="Select Export Folder")
        if not folder:
            return

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        export_dir = os.path.join(folder, f"hotel_backup_{timestamp}")
        os.makedirs(export_dir, exist_ok=True)

        conn = None
        exported = 0
        try:
            conn = get_connection()
            cursor = conn.cursor()

            for table, var in self.backup_vars.items():
                if not var.get():
                    continue
                cursor.execute(f"SELECT * FROM {table}")
                rows = cursor.fetchall()
                cols = [desc[0] for desc in cursor.description]

                filepath = os.path.join(export_dir, f"{table}.csv")
                with open(filepath, "w", newline="", encoding="utf-8") as f:
                    writer = csv.writer(f)
                    writer.writerow(cols)
                    writer.writerows(rows)
                exported += 1

            messagebox.showinfo("Success", f"Exported {exported} tables to:\n{export_dir}")

        except Exception as e:
            messagebox.showerror("Database Error", f"Error: {e}")
        finally:
            if conn and not conn.closed:
                conn.close()

    def browse_file(self):
        filepath = filedialog.askopenfilename(title="Select CSV File", filetypes=[("CSV Files", "*.csv")])
        if filepath:
            self.selected_file = filepath
            self.lbl_file.config(text=os.path.basename(filepath), fg="black")

    def restore_csv(self):
        if not self.selected_file:
            messagebox.showerror("Error", "Please select a CSV file")
            return

        confirm = messagebox.askyesno("Confirm", "Restore data into 'customer' table? This will insert all rows from the CSV.")
        if not confirm:
            return

        conn = None
        try:
            with open(self.selected_file, "r", encoding="utf-8") as f:
                reader = csv.reader(f)
                headers = next(reader)
                rows = list(reader)

            conn = get_connection()
            cursor = conn.cursor()

            placeholders = ",".join(["%s"] * len(headers))
            cols = ",".join(headers)
            query = f"INSERT INTO customer ({cols}) VALUES ({placeholders}) ON CONFLICT (Ref) DO NOTHING"

            count = 0
            for row in rows:
                cursor.execute(query, row)
                count += cursor.rowcount
            conn.commit()

            messagebox.showinfo("Success", f"Restored {count} rows into customer table")

        except Exception as e:
            messagebox.showerror("Error", f"Restore failed: {e}")
        finally:
            if conn and not conn.closed:
                conn.close()
