from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
from db import get_connection  # Your MySQL connection function

class reportClass:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Result Management System")
        self.root.geometry("1200x480+80+170")
        self.root.config(bg="white")
        self.root.focus_force()

        # === Title ===
        Label(
            self.root,
            text="View Student Results",
            font=("goudy old style", 20, "bold"),
            bg="#190373",
            fg="white"
        ).place(x=10, y=15, width=1255, height=50)

        # ===== variables =====
        self.var_search = StringVar()
        self.var_id = None
        self.result_labels = {}

        # ===== search =====
        Label(self.root, text="Search By Roll No.", font=("goudy old style", 20,'bold'), bg="white").place(x=280,y=100)
        Entry(self.root, textvariable=self.var_search, font=("goudy old style",20), bg="lightyellow").place(x=520,y=100,width=150)
        Button(self.root, text='Search', font=("goudy old style",15,'bold'), bg="#66030B", fg="white", cursor="hand2", command=self.search).place(x=680,y=100,width=100,height=35)
        Button(self.root, text='Clear', font=("goudy old style",15,'bold'), bg="#709B99", fg="white", cursor="hand2", command=self.clear).place(x=800,y=100,width=100,height=35)

        # ===== fetch columns from DB dynamically =====
        con = get_connection()
        cur = con.cursor()
        try:
            cur.execute("SHOW COLUMNS FROM result")
            columns = [col[0] for col in cur.fetchall()]
        except Exception as ex:
            messagebox.showerror("Error", f"Error fetching columns: {str(ex)}", parent=self.root)
            columns = []
        finally:
            cur.close()
            con.close()

        # ===== display column labels =====
        x_positions = []
        step = 150
        start_x = 150
        for i in range(len(columns)):
            x_positions.append(start_x + i*step)

        for i, col in enumerate(columns):
            Label(self.root, text=col.capitalize(), font=("goudy old style",15,'bold'), bg="white", bd=2, relief=GROOVE).place(x=x_positions[i], y=230, width=150, height=50)

        # Result display labels
        for i, col in enumerate(columns):
            lbl = Label(self.root, font=("goudy old style",15,'bold'), bg="white", bd=2, relief=GROOVE)
            lbl.place(x=x_positions[i], y=280, width=150, height=50)
            self.result_labels[col] = lbl

        # Delete button
        Button(self.root, text='Delete', font=("goudy old style",15,'bold'), bg="#DC0808", fg="white", cursor="hand2", command=self.delete).place(x=500,y=350,width=150,height=35)

    # =========================================================
    def search(self):
        roll = self.var_search.get()
        if roll == "":
            messagebox.showerror("Error", "Roll No. is required", parent=self.root)
            return

        con = get_connection()
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM result WHERE roll=%s", (roll,))
            row = cur.fetchone()
            if row:
                self.var_id = row[0]
                for i, key in enumerate(self.result_labels.keys()):
                    self.result_labels[key].config(text=row[i])
            else:
                messagebox.showerror("Error", "No record found", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}")
        finally:
            cur.close()
            con.close()

    # =========================================================
    def clear(self):
        self.var_id = None
        self.var_search.set("")
        for lbl in self.result_labels.values():
            lbl.config(text="")

    # =========================================================
    def delete(self):
        if not self.var_id:
            messagebox.showerror("Error", "Search Student result first.", parent=self.root)
            return

        con = get_connection()
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM result WHERE rid=%s", (self.var_id,))
            row = cur.fetchone()
            if not row:
                messagebox.showerror("Error", "Invalid Student Result.", parent=self.root)
            else:
                op = messagebox.askyesno("Confirm", "Do you want to Delete?", parent=self.root)
                if op:
                    cur.execute("DELETE FROM result WHERE rid=%s", (self.var_id,))
                    con.commit()
                    messagebox.showinfo("Delete", "Result deleted successfully", parent=self.root)
                    self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}")
        finally:
            cur.close()
            con.close()


if __name__ == "__main__":
    root = Tk()
    obj = reportClass(root)
    root.mainloop() 