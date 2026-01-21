from tkinter import *
from PIL import Image, ImageTk
from course import CourseClass
from student import StudentClass
from result import resultClass
from report import reportClass
from tkinter import messagebox
import os
from db import get_connection  # your MySQL connection helper

class RMS:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Result Management System")
        self.root.geometry("1350x700+0+0")
        self.root.config(bg="white")

        # === Title ===
        title = Label(
            self.root,
            text="Student Result Management System",
            font=("goudy old style", 20, "bold"),
            bg="#033054",
            fg="white"
        ).place(x=0, y=0, relwidth=1, height=50)

        # === Menu Frame ===
        M_Frame = Frame(self.root, bg="white", bd=2, relief=RIDGE)
        M_Frame.place(x=20, y=70, width=1250, height=80)

        # Button sizes & positions
        btn_width = 187
        btn_height = 40
        gap = 15
        y_position = 20

        # Buttons
        Button(M_Frame, text="Course", font=("goudy old style", 13, "bold"), bg="#0b5377", fg="white",
               cursor="hand2", command=self.add_course).place(x=25, y=y_position, width=btn_width, height=btn_height)

        Button(M_Frame, text="Student", font=("goudy old style", 13, "bold"), bg="#0b5377", fg="white",
               cursor="hand2", command=self.add_student).place(x=25 + (btn_width + gap) * 1, y=y_position,
                                                               width=btn_width, height=btn_height)

        Button(M_Frame, text="Result", font=("goudy old style", 13, "bold"), bg="#0b5377", fg="white",
               cursor="hand2", command=self.add_result).place(x=25 + (btn_width + gap) * 2, y=y_position,
                                                              width=btn_width, height=btn_height)

        Button(M_Frame, text="View Result", font=("goudy old style", 13, "bold"), bg="#0b5377", fg="white",
               cursor="hand2", command=self.add_report).place(x=25 + (btn_width + gap) * 3, y=y_position,
                                                               width=btn_width, height=btn_height)

        Button(M_Frame, text="Log Out", font=("goudy old style", 13, "bold"), bg="#0b5377", fg="white",
               cursor="hand2", command=self.logout).place(x=25 + (btn_width + gap) * 4, y=y_position,
                                                          width=btn_width, height=btn_height)

        Button(M_Frame, text="Exit", font=("goudy old style", 13, "bold"), bg="#0b5377", fg="white",
               cursor="hand2", command=self.exit_).place(x=25 + (btn_width + gap) * 5, y=y_position,
                                                          width=btn_width, height=btn_height)

        # === Background Image ===
        self.bg_img = Image.open("image/image1.jpeg")
        self.bg_img = self.bg_img.resize((920, 350), Image.LANCZOS)
        self.bg_img = ImageTk.PhotoImage(self.bg_img)
        Label(self.root, image=self.bg_img).place(x=300, y=180, width=920, height=350)

        # === Info Labels ===
        box_width = 230
        box_height = 70
        gap_x = 15
        start_x = 500
        y_pos = 550

        self.lbl_course = Label(self.root, text="Total Courses\n[0]", font=("goudy old style", 20), bd=2, relief=RIDGE,
                                bg="#e43b06", fg="white", justify=CENTER)
        self.lbl_course.place(x=start_x, y=y_pos, width=box_width, height=box_height)

        self.lbl_student = Label(self.root, text="Total Students\n[0]", font=("goudy old style", 20), bd=2, relief=RIDGE,
                                 bg="#0676ad", fg="white", justify=CENTER)
        self.lbl_student.place(x=start_x + box_width + gap_x, y=y_pos, width=box_width, height=box_height)

        self.lbl_result = Label(self.root, text="Total Results\n[0]", font=("goudy old style", 20), bd=2, relief=RIDGE,
                                bg="#038074", fg="white", justify=CENTER)
        self.lbl_result.place(x=start_x + 2 * (box_width + gap_x), y=y_pos, width=box_width, height=box_height)

        # === Footer ===
        Label(self.root, text="SRMS - Student Result Management System | Contact us for any Technical Issue: 9136xxxxxx",
              font=("goudy old style", 10, "bold"), bg="#262626", fg="white").pack(side=BOTTOM, fill=X)

        self.update_details()

    # ======================== Update Info ========================
    def update_details(self):
        try:
            con = get_connection()
            cur = con.cursor()

            # Get counts directly from database
            cur.execute("SELECT COUNT(*) FROM course")
            total_courses = cur.fetchone()[0]
            self.lbl_course.config(text=f"Total Courses\n[{total_courses}]")

            cur.execute("SELECT COUNT(*) FROM student")
            total_students = cur.fetchone()[0]
            self.lbl_student.config(text=f"Total Students\n[{total_students}]")

            cur.execute("SELECT COUNT(*) FROM result")
            total_results = cur.fetchone()[0]
            self.lbl_result.config(text=f"Total Results\n[{total_results}]")

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}")
        finally:
            if cur:
                cur.close()
            if con:
                con.close()

        # Refresh counts every 1 second
        self.root.after(1000, self.update_details)

    # ======================== Open Windows ========================
    def add_course(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = CourseClass(self.new_win)

    def add_student(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = StudentClass(self.new_win)

    def add_result(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = resultClass(self.new_win)

    def add_report(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = reportClass(self.new_win)

    # ======================== Logout / Exit ========================
    def logout(self):
        op = messagebox.askyesno("Confirm", "Do you really want to logout?", parent=self.root)
        if op:
            self.root.destroy()
            os.system("python login.py")

    def exit_(self):
        op = messagebox.askyesno("Confirm", "Do you really want to Exit?", parent=self.root)
        if op:
            self.root.destroy()


if __name__ == "__main__":
    root = Tk()
    obj = RMS(root)
    root.mainloop()

