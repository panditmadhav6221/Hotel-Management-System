from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import csv
import os
from config import get_connection


class CSVExportWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("CSV Export")
        self.root.geometry("500x350+400+200")

        lbl_title = Label(self.root, text="EXPORT TO CSV", font=("times new roman", 16, "bold"),
                          bg="black", fg="gold", bd=4, relief=RIDGE)
        lbl_title.pack(fill=X, padx=10, pady=10)

        Label(self.root, text="Select tables to export:", font=("arial", 12, "bold")).pack(anchor=W, padx=20, pady=5)

        tables = ["customer", "room", "details", "staff", "payments", "room_service", "feedback", "checkin_log"]
        self.vars = {}
        for table in tables:
            var = BooleanVar(value=True)
            Checkbutton(self.root, text=table, variable=var, font=("arial", 11)).pack(anchor=W, padx=40)
            self.vars[table] = var

        Button(self.root, text="Export Selected to CSV", command=self.export,
               font=("arial", 12, "bold"), bg="green", fg="white", width=25).pack(pady=20)

    def export(self):
        from tkinter import filedialog
        folder = filedialog.askdirectory(title="Select Export Folder")
        if not folder:
            return

        conn = None
        count = 0
        try:
            conn = get_connection()
            cursor = conn.cursor()

            for table, var in self.vars.items():
                if not var.get():
                    continue
                cursor.execute(f"SELECT * FROM {table}")
                rows = cursor.fetchall()
                cols = [desc[0] for desc in cursor.description]

                filepath = os.path.join(folder, f"{table}.csv")
                with open(filepath, "w", newline="", encoding="utf-8") as f:
                    writer = csv.writer(f)
                    writer.writerow(cols)
                    writer.writerows(rows)
                count += 1

            messagebox.showinfo("Success", f"Exported {count} tables to:\n{folder}")

        except Exception as e:
            messagebox.showerror("Database Error", f"Error: {e}")
        finally:
            if conn and not conn.closed:
                conn.close()
