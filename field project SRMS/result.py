from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk, messagebox
from db import get_connection  # Your MySQL connection function

class resultClass:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Result Management System")
        self.root.geometry("1200x480+80+170")
        self.root.config(bg="white")
        self.root.focus_force()

        # === Title ===
        title = Label(
            self.root,
            text="Add Student Results",
            font=("goudy old style", 20, "bold"),
            bg="#EC8404",
            fg="black"
        ).place(x=10, y=15, width=1255, height=50)

        #====variables====
        self.var_roll = StringVar()
        self.var_name = StringVar()
        self.var_course = StringVar()
        self.var_marks = StringVar()
        self.var_full_marks = StringVar()
        self.roll_list = []

        #=====widgets=======
        Label(self.root, text="Select Student", font=("goudy old style", 20, 'bold'), bg="white").place(x=50, y=100)
        Label(self.root, text="Name", font=("goudy old style", 20, 'bold'), bg="white").place(x=50, y=160)
        Label(self.root, text="Course", font=("goudy old style", 20, 'bold'), bg="white").place(x=50, y=220)
        Label(self.root, text="Marks Obtained", font=("goudy old style", 20, 'bold'), bg="white").place(x=50, y=280)
        Label(self.root, text="Full Marks", font=("goudy old style", 20, 'bold'), bg="white").place(x=50, y=340)

        # Combobox for selecting student
        self.txt_student = ttk.Combobox(
            self.root,
            textvariable=self.var_roll,
            values=self.roll_list,
            font=("goudy old style", 15, 'bold'),
            state='readonly',
            justify=CENTER
        )
        self.txt_student.place(x=280, y=100, width=200)
        self.txt_student.set("Select")

        # Fetch roll numbers AFTER creating combobox
        self.fetch_roll()

        # Search button
        Button(
            self.root,
            text='Search',
            font=("goudy old style", 15, 'bold'),
            bg="#208de6",
            fg="white",
            cursor="hand2",
            command=self.search
        ).place(x=500, y=100, width=100, height=28)

        # Entry fields
        Entry(self.root, textvariable=self.var_name, font=("goudy old style", 20, 'bold'), bg="lightyellow", state='readonly').place(x=280, y=160, width=320)
        Entry(self.root, textvariable=self.var_course, font=("goudy old style", 20, 'bold'), bg="lightyellow", state='readonly').place(x=280, y=220, width=320)
        Entry(self.root, textvariable=self.var_marks, font=("goudy old style", 20, 'bold'), bg="lightyellow").place(x=280, y=280, width=320)
        Entry(self.root, textvariable=self.var_full_marks, font=("goudy old style", 20, 'bold'), bg="lightyellow").place(x=280, y=340, width=320)

        # Buttons
        Button(self.root, text="Submit", font=("times new roman", 15), bg="lightgreen", activebackground="lightgreen", cursor="hand2", command=self.add).place(x=300, y=420, width=120, height=35)
        Button(self.root, text="Clear", font=("times new roman", 15), bg="lightgray", activebackground="lightgray", cursor="hand2", command=self.clear).place(x=430, y=420, width=120, height=35)

        # Background image
        self.bg_img = Image.open("image/result1.jpg")
        self.bg_img = self.bg_img.resize((500, 300), Image.LANCZOS)
        self.bg_img = ImageTk.PhotoImage(self.bg_img)
        Label(self.root, image=self.bg_img).place(x=630, y=100)

    #================================================================
    def fetch_roll(self):
        con = get_connection()
        cur = con.cursor()
        try:
            cur.execute("SELECT roll FROM student")
            rows = cur.fetchall()
            if rows:
                self.roll_list = [row[0] for row in rows]
                # update combobox values
                self.txt_student['values'] = self.roll_list
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}")
        finally:
            cur.close()
            con.close()

    #==================================================================
    def search(self):
        con = get_connection()
        cur = con.cursor()
        try:
            cur.execute("SELECT name, course_id FROM student WHERE roll=%s", (self.var_roll.get(),))
            row = cur.fetchone()
            if row:
                self.var_name.set(row[0])
                # get course name from course_id
                cur.execute("SELECT name FROM course WHERE cid=%s", (row[1],))
                course_row = cur.fetchone()
                if course_row:
                    self.var_course.set(course_row[0])
            else:
                messagebox.showerror("Error", "No record found", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}")
        finally:
            cur.close()
            con.close()

    #=======================================================================
    def add(self):
        con = get_connection()
        cur = con.cursor()
        try:
            if self.var_name.get() == "":
                messagebox.showerror("Error","Please first search student record",parent=self.root)
                return
            if self.var_marks.get() == "" or self.var_full_marks.get() == "":
                messagebox.showerror("Error","Marks fields cannot be empty",parent=self.root)
                return

            try:
                marks = int(self.var_marks.get())
                full_marks = int(self.var_full_marks.get())
            except ValueError:
                messagebox.showerror("Error", "Marks must be numbers only", parent=self.root)
                return

            if marks > full_marks:
                messagebox.showerror("Error","Marks obtained cannot be greater than full marks",parent=self.root)
                return

            # check if result already exists
            cur.execute("SELECT * FROM result WHERE roll=%s AND course_id=(SELECT cid FROM course WHERE name=%s)",
                        (self.var_roll.get(), self.var_course.get()))
            row = cur.fetchone()
            if row:
                messagebox.showerror("Error","Result already present.",parent=self.root)
            else:
                per = (marks * 100) / full_marks
                cur.execute(
                    "INSERT INTO result (roll, course_id, marks_obtained, full_marks, percentage) VALUES (%s,(SELECT cid FROM course WHERE name=%s),%s,%s,%s)",
                    (self.var_roll.get(), self.var_course.get(), marks, full_marks, round(per, 2))
                )
                con.commit()
                messagebox.showinfo("Success","Result Added Successfully",parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}")
        finally:
            cur.close()
            con.close()

    #==================================================================
    def clear(self):
        self.var_roll.set("Select")
        self.var_name.set("")
        self.var_course.set("")
        self.var_marks.set("")
        self.var_full_marks.set("")


if __name__ == "__main__":
    root = Tk()
    obj = resultClass(root)
    root.mainloop()

