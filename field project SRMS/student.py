from tkinter import *
from tkinter import ttk, messagebox
from datetime import datetime
import pymysql

# Database connection
def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="rms"  # <-- your database name
    )

# Date validation
def is_valid_date(date_text):
    try:
        return datetime.strptime(date_text, "%Y-%m-%d")  # Use YYYY-MM-DD format
    except ValueError:
        return None

class StudentClass:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Result Management System")
        self.root.geometry("1200x500+80+120")
        self.root.config(bg="white")
        self.root.focus_force()

        # Variables
        self.var_roll = StringVar()
        self.var_name = StringVar()
        self.var_email = StringVar()
        self.var_gender = StringVar()
        self.var_dob = StringVar()
        self.var_contact = StringVar()
        self.var_course = StringVar()
        self.var_a_date = StringVar()
        self.var_state = StringVar()
        self.var_city = StringVar()
        self.var_pin = StringVar()
        self.var_search = StringVar()

        # Title
        title = Label(self.root, text="Manage Student Details", font=("goudy old style", 20, "bold"),
                      bg="#5E020C", fg="white").place(x=10, y=15, width=1180, height=35)

        # Labels and entries
        Label(self.root, text="Roll No", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=60)
        Label(self.root, text="Name", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=100)
        Label(self.root, text="Email", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=140)
        Label(self.root, text="Gender", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=180)
        Label(self.root, text="State", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=220)
        Label(self.root, text="City", font=("goudy old style", 15, "bold"), bg="white").place(x=310, y=220)
        Label(self.root, text="Pincode", font=("goudy old style", 15, "bold"), bg="white").place(x=490, y=220)
        Label(self.root, text="Address", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=260)

        Label(self.root, text="D.O.B", font=("goudy old style", 15, "bold"), bg="white").place(x=350, y=60)
        Label(self.root, text="Contact", font=("goudy old style", 15, "bold"), bg="white").place(x=350, y=100)
        Label(self.root, text="Admission Date", font=("goudy old style", 15, "bold"), bg="white").place(x=350, y=140)
        Label(self.root, text="Course List", font=("goudy old style", 15, "bold"), bg="white").place(x=350, y=180)

        # Entry fields
        self.txt_roll = Entry(self.root, textvariable=self.var_roll, font=("goudy old style", 15, "bold"), bg="lightyellow")
        self.txt_roll.place(x=150, y=60, width=185)
        Entry(self.root, textvariable=self.var_name, font=("goudy old style", 15, "bold"), bg="lightyellow").place(x=150, y=100, width=185)
        Entry(self.root, textvariable=self.var_email, font=("goudy old style", 15, "bold"), bg="lightyellow").place(x=150, y=140, width=185)

        self.txt_gender = ttk.Combobox(self.root, textvariable=self.var_gender, values=("Select", "Male", "Female", "Other"), font=("goudy old style", 15, "bold"), state='readonly', justify=CENTER)
        self.txt_gender.place(x=150, y=180, width=185)
        self.txt_gender.current(0)

        Entry(self.root, textvariable=self.var_state, font=("goudy old style", 15, "bold"), bg="lightyellow").place(x=150, y=220, width=150)
        Entry(self.root, textvariable=self.var_city, font=("goudy old style", 15, "bold"), bg="lightyellow").place(x=380, y=220, width=100)
        Entry(self.root, textvariable=self.var_pin, font=("goudy old style", 15, "bold"), bg="lightyellow").place(x=580, y=220, width=105)

        self.txt_address = Text(self.root, font=("goudy old style", 15, "bold"), bg="lightyellow")
        self.txt_address.place(x=150, y=260, width=540, height=100)

        Entry(self.root, textvariable=self.var_dob, font=("goudy old style", 15, "bold"), bg="lightyellow").place(x=490, y=60, width=200)
        Entry(self.root, textvariable=self.var_contact, font=("goudy old style", 15, "bold"), bg="lightyellow").place(x=490, y=100, width=200)
        Entry(self.root, textvariable=self.var_a_date, font=("goudy old style", 15, "bold"), bg="lightyellow").place(x=490, y=140, width=200)

        self.course_list = []
        self.fetch_course()
        self.txt_course = ttk.Combobox(self.root, textvariable=self.var_course, values=self.course_list, font=("goudy old style", 15, "bold"), state='readonly', justify=CENTER)
        self.txt_course.place(x=490, y=180, width=200)
        self.txt_course.set("Select")

        # Buttons
        Button(self.root, text='Save', font=("goudy old style", 15, "bold"), bg="#208de6", fg="white", cursor="hand2", command=self.add).place(x=150, y=400, width=110, height=40)
        Button(self.root, text='Update', font=("goudy old style", 15, "bold"), bg="#ea1a9a", fg="white", cursor="hand2", command=self.update).place(x=270, y=400, width=110, height=40)
        Button(self.root, text='Delete', font=("goudy old style", 15, "bold"), bg="#f21515", fg="white", cursor="hand2", command=self.delete).place(x=390, y=400, width=110, height=40)
        Button(self.root, text='Clear', font=("goudy old style", 15, "bold"), bg="#ab13f1", fg="white", cursor="hand2", command=self.clear).place(x=510, y=400, width=110, height=40)

        # Search
        Label(self.root, text="Roll no", font=("goudy old style", 15, "bold"), bg="white").place(x=720, y=60)
        Entry(self.root, textvariable=self.var_search, font=("goudy old style", 15, "bold"), bg="lightyellow").place(x=800, y=60, width=180)
        Button(self.root, text='Search', font=("goudy old style", 15, "bold"), bg="#208de6", fg="white", cursor="hand2", command=self.search).place(x=1005, y=60, width=120, height=28)

        # Table
        self.C_Frame = Frame(self.root, bd=2, relief=RIDGE)
        self.C_Frame.place(x=700, y=100, width=485, height=340)

        scrollx = Scrollbar(self.C_Frame, orient=HORIZONTAL)
        scrolly = Scrollbar(self.C_Frame, orient=VERTICAL)

        self.CourseTable = ttk.Treeview(self.C_Frame, columns=("roll","name","email","gender","dob","contact","admission","course","state","city","pin","address"), xscrollcommand=scrollx.set, yscrollcommand=scrolly.set)

        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.CourseTable.xview)
        scrolly.config(command=self.CourseTable.yview)

        for col in ["roll","name","email","gender","dob","contact","admission","course","state","city","pin","address"]:
            self.CourseTable.heading(col, text=col.capitalize())
            self.CourseTable.column(col, width=100 if col!="address" else 200)
        self.CourseTable["show"] = "headings"
        self.CourseTable.pack(fill=BOTH, expand=1)
        self.CourseTable.bind("<ButtonRelease-1>", self.get_data)

        self.show()

    # Fetch courses from database
    def fetch_course(self):
        con = get_connection()
        cur = con.cursor()
        try:
            cur.execute("SELECT name FROM course")
            rows = cur.fetchall()
            for row in rows:
                self.course_list.append(row[0])
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}")
        finally:
            cur.close()
            con.close()

    # Show all students
    def show(self):
        con = get_connection()
        cur = con.cursor()
        try:
            cur.execute("""SELECT s.roll, s.name, s.email, s.gender, s.dob, s.contact, s.admission, 
                           c.name as course, s.state, s.city, s.pin, s.address 
                           FROM student s LEFT JOIN course c ON s.course_id=c.cid""")
            rows = cur.fetchall()
            self.CourseTable.delete(*self.CourseTable.get_children())
            for row in rows:
                self.CourseTable.insert('', END, values=row)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}")
        finally:
            cur.close()
            con.close()

    # Clear all fields
    def clear(self):
        self.var_roll.set("")
        self.var_name.set("")
        self.var_email.set("")
        self.var_gender.set("Select")
        self.var_dob.set("")
        self.var_contact.set("")
        self.var_a_date.set("")
        self.var_course.set("Select")
        self.var_state.set("")
        self.var_city.set("")
        self.var_pin.set("")
        self.txt_address.delete("1.0", END)
        self.txt_roll.config(state=NORMAL)
        self.var_search.set("")
        self.show()

    # Get selected row
    def get_data(self, ev):
        r = self.CourseTable.focus()
        if not r: return
        content = self.CourseTable.item(r)
        row = content.get("values")
        if not row: return
        self.var_roll.set(row[0])
        self.var_name.set(row[1])
        self.var_email.set(row[2])
        self.var_gender.set(row[3])
        self.var_dob.set(row[4])
        self.var_contact.set(row[5])
        self.var_a_date.set(row[6])
        self.var_course.set(row[7])
        self.var_state.set(row[8])
        self.var_city.set(row[9])
        self.var_pin.set(row[10])
        self.txt_address.delete("1.0", END)
        self.txt_address.insert(END, row[11])
        self.txt_roll.config(state='readonly')

    # Add student
    def add(self):
        con = get_connection()
        cur = con.cursor()
        try:
            if self.var_roll.get() == "":
                messagebox.showerror("Error", "Roll No is required", parent=self.root)
                return
            dob_dt = is_valid_date(self.var_dob.get())
            a_dt = is_valid_date(self.var_a_date.get())
            if not dob_dt or not a_dt:
                messagebox.showerror("Error", "Dates must be in YYYY-MM-DD format", parent=self.root)
                return
            cur.execute("SELECT * FROM student WHERE roll=%s", (self.var_roll.get(),))
            if cur.fetchone() is not None:
                messagebox.showerror("Error", "Roll No already exists", parent=self.root)
                return
            # Get course_id
            cur.execute("SELECT cid FROM course WHERE name=%s", (self.var_course.get(),))
            course_row = cur.fetchone()
            course_id = course_row[0] if course_row else None
            cur.execute("""INSERT INTO student(roll,name,email,gender,dob,contact,admission,course_id,state,city,pin,address)
                           VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
                        (self.var_roll.get(), self.var_name.get(), self.var_email.get(), self.var_gender.get(),
                         self.var_dob.get(), self.var_contact.get(), self.var_a_date.get(), course_id,
                         self.var_state.get(), self.var_city.get(), self.var_pin.get(), self.txt_address.get("1.0", END)))
            con.commit()
            messagebox.showinfo("Success", "Student added successfully", parent=self.root)
            self.show()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}")
        finally:
            cur.close()
            con.close()

    # Update student
    def update(self):
        con = get_connection()
        cur = con.cursor()
        try:
            if self.var_roll.get() == "":
                messagebox.showerror("Error", "Roll No is required", parent=self.root)
                return
            dob_dt = is_valid_date(self.var_dob.get())
            a_dt = is_valid_date(self.var_a_date.get())
            if not dob_dt or not a_dt:
                messagebox.showerror("Error", "Dates must be in YYYY-MM-DD format", parent=self.root)
                return
            cur.execute("SELECT * FROM student WHERE roll=%s", (self.var_roll.get(),))
            if cur.fetchone() is None:
                messagebox.showerror("Error", "Select a student from the table", parent=self.root)
                return
            # Get course_id
            cur.execute("SELECT cid FROM course WHERE name=%s", (self.var_course.get(),))
            course_row = cur.fetchone()
            course_id = course_row[0] if course_row else None
            cur.execute("""UPDATE student SET name=%s,email=%s,gender=%s,dob=%s,contact=%s,admission=%s,course_id=%s,
                           state=%s,city=%s,pin=%s,address=%s WHERE roll=%s""",
                        (self.var_name.get(), self.var_email.get(), self.var_gender.get(),
                         self.var_dob.get(), self.var_contact.get(), self.var_a_date.get(),
                         course_id, self.var_state.get(), self.var_city.get(), self.var_pin.get(),
                         self.txt_address.get("1.0", END), self.var_roll.get()))
            con.commit()
            messagebox.showinfo("Success", "Student updated successfully", parent=self.root)
            self.show()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}")
        finally:
            cur.close()
            con.close()

    # Delete student
    def delete(self):
        con = get_connection()
        cur = con.cursor()
        try:
            if self.var_roll.get() == "":
                messagebox.showerror("Error", "Roll No is required", parent=self.root)
                return
            cur.execute("SELECT * FROM student WHERE roll=%s", (self.var_roll.get(),))
            if cur.fetchone() is None:
                messagebox.showerror("Error", "Select a student from the table", parent=self.root)
                return
            op = messagebox.askyesno("Confirm", "Do you want to delete?", parent=self.root)
            if op:
                cur.execute("DELETE FROM student WHERE roll=%s", (self.var_roll.get(),))
                con.commit()
                messagebox.showinfo("Success", "Student deleted successfully", parent=self.root)
                self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}")
        finally:
            cur.close()
            con.close()

    # Search student by roll no
    def search(self):
        con = get_connection()
        cur = con.cursor()
        try:
            cur.execute("""SELECT s.roll, s.name, s.email, s.gender, s.dob, s.contact, s.admission, 
                           c.name as course, s.state, s.city, s.pin, s.address 
                           FROM student s LEFT JOIN course c ON s.course_id=c.cid
                           WHERE s.roll=%s""", (self.var_search.get(),))
            row = cur.fetchone()
            self.CourseTable.delete(*self.CourseTable.get_children())
            if row:
                self.CourseTable.insert('', END, values=row)
            else:
                messagebox.showerror("Error", "No record found", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}")
        finally:
            cur.close()
            con.close()


if __name__ == "__main__":
    root = Tk()
    obj = StudentClass(root)
    root.mainloop()










