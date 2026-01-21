from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk, messagebox
import mysql.connector
from db import get_connection   # using helper function

class CourseClass:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Result Management System")
        self.root.geometry("1200x480+80+170")
        self.root.config(bg="white")
        self.root.focus_force()

        # === Title ===
        title = Label(
            self.root,
            text="Manage Course Details",
            font=("goudy old style", 20, "bold"),
            bg="#033054",
            fg="white"
        ).place(x=10, y=15, width=1255, height=35)

        # === Variables ===
        self.var_course = StringVar()
        self.var_duration = StringVar()
        self.var_charges = StringVar()
        self.var_duration_unit = StringVar() 

        # === Widgets ===
        lbl_courseName = Label(self.root, text="Course Name", font=("goudy old style",15,'bold'), bg="white").place(x=10,y=60)
        lbl_duration = Label(self.root, text="Duration", font=("goudy old style",15,'bold'), bg="white").place(x=10,y=100)
        lbl_charges = Label(self.root, text="Charges", font=("goudy old style",15,'bold'), bg="white").place(x=10,y=140)
        lbl_description = Label(self.root, text="Descriptions", font=("goudy old style",15,'bold'), bg="white").place(x=10,y=180)

        self.txt_courseName = Entry(self.root, textvariable=self.var_course, font=("goudy old style",15,'bold'), bg="lightyellow")
        self.txt_courseName.place(x=150,y=60,width=200)

        txt_duration = Entry(self.root, textvariable=self.var_duration, font=("goudy old style",15,'bold'), bg="lightyellow").place(x=150,y=100,width=200)

        # Dropdown for Unit
        combo_unit = ttk.Combobox(self.root, textvariable=self.var_duration_unit, font=("goudy old style",15,'bold'), state="readonly", justify=CENTER)
        combo_unit['values'] = ("Days", "Months", "Years")
        combo_unit.place(x=240, y=100, width=110)
        combo_unit.current(0)

        txt_charges = Entry(self.root, textvariable=self.var_charges, font=("goudy old style",15,'bold'), bg="lightyellow").place(x=150,y=140,width=200)

        self.txt_description = Text(self.root, font=("goudy old style",15,'bold'), bg="lightyellow")
        self.txt_description.place(x=150, y=180, width=500, height=130)

        # Buttons
        Button(self.root, text='Save', font=("goudy old style",15,'bold'), bg="#208de6", fg="white", cursor="hand2", command=self.add).place(x=150,y=400,width=110,height=40)
        Button(self.root, text='Update', font=("goudy old style",15,'bold'), bg="#ea1a9a", fg="white", cursor="hand2", command=self.update).place(x=270,y=400,width=110,height=40)
        Button(self.root, text='Delete', font=("goudy old style",15,'bold'), bg="#f21515", fg="white", cursor="hand2", command=self.delete).place(x=390,y=400,width=110,height=40)
        Button(self.root, text='Clear', font=("goudy old style",15,'bold'), bg="#ab13f1", fg="white", cursor="hand2", command=self.clear).place(x=510,y=400,width=110,height=40)

        # Search Panel
        self.var_search = StringVar()
        lbl_search_courseName = Label(self.root, text="Search Course", font=("goudy old style",15,'bold'), bg="white").place(x=720,y=60)
        txt_search_courseName = Entry(self.root, textvariable=self.var_search, font=("goudy old style",15,'bold'), bg="lightyellow").place(x=850,y=60,width=180)
        Button(self.root, text='Search', font=("goudy old style",15,'bold'), bg="#208de6", fg="white", cursor="hand2", command=self.search).place(x=1050,y=60,width=120,height=28)

        # Table Frame
        self.C_Frame = Frame(self.root, bd=2, relief=RIDGE)
        self.C_Frame.place(x=720,y=100,width=470,height=340)

        scrolly = Scrollbar(self.C_Frame, orient=VERTICAL)
        scrollx = Scrollbar(self.C_Frame, orient=HORIZONTAL)

        self.CourseTable = ttk.Treeview(self.C_Frame, columns=("cid","Name","Duration","Charges","Description"),
                                        xscrollcommand=scrollx.set, yscrollcommand=scrolly.set)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.CourseTable.xview)
        scrolly.config(command=self.CourseTable.yview)

        self.CourseTable.heading("cid",text="Course ID")
        self.CourseTable.heading("Name",text="Name")
        self.CourseTable.heading("Duration",text="Duration")
        self.CourseTable.heading("Charges",text="Charges")
        self.CourseTable.heading("Description",text="Description")
        self.CourseTable["show"]='headings'

        self.CourseTable.column("cid",width=100)
        self.CourseTable.column("Name",width=100)
        self.CourseTable.column("Duration",width=100)
        self.CourseTable.column("Charges",width=100)
        self.CourseTable.column("Description",width=150)        
        
        self.CourseTable.pack(fill=BOTH,expand=1)
        self.CourseTable.bind("<ButtonRelease-1>",self.get_data)
        self.show()

    # ======================================================================
    def clear(self):
        self.show()
        self.var_course.set("")
        self.var_duration.set("")
        self.var_charges.set("")
        self.var_search.set("")
        self.txt_description.delete('1.0',END)
        self.txt_courseName.config(state=NORMAL)

    def delete(self):
        con = get_connection()
        cur = con.cursor()
        try:
            if self.var_course.get()=="":
                messagebox.showerror("Error","Course Name required.",parent=self.root)
            else:
                cur.execute("SELECT * FROM course WHERE Name=%s",(self.var_course.get(),))
                row = cur.fetchone()
                if row==None:
                    messagebox.showerror("Error","Please select a course from the list first.",parent=self.root)
                else:
                    op = messagebox.askyesno("Confirm","Do you want to Delete?",parent=self.root)
                    if op==True:
                        cur.execute("DELETE FROM course WHERE Name=%s",(self.var_course.get(),))
                        con.commit()
                        messagebox.showinfo("Delete","Course deleted successfully",parent=self.root)
                        self.clear()
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to {str(ex)}")
        finally:
            cur.close()
            con.close()

    def get_data(self,ev):
        self.txt_courseName.config(state='readonly')
        r = self.CourseTable.focus()
        content = self.CourseTable.item(r)
        row = content["values"]
        self.var_course.set(row[1])
        self.var_duration.set(row[2])
        self.var_charges.set(row[3])
        self.txt_description.delete('1.0',END)
        self.txt_description.insert(END,row[4])

    def add(self):
        con = get_connection()
        cur = con.cursor()
        try:
            if self.var_course.get()=="":
                messagebox.showerror("Error","Course Name required.",parent=self.root)
            else:
                cur.execute("SELECT * FROM course WHERE Name=%s",(self.var_course.get(),))
                row = cur.fetchone()
                if row!=None:
                    messagebox.showerror("Error","Course already exists.",parent=self.root)
                else:
                    duration_value = self.var_duration.get() + " " + self.var_duration_unit.get()
                    cur.execute("INSERT INTO course (Name,Duration,Charges,Description) VALUES (%s,%s,%s,%s)",
                                (self.var_course.get(),
                                 duration_value,
                                 self.var_charges.get(),
                                 self.txt_description.get("1.0",END)))
                    con.commit()
                    messagebox.showinfo("Success","Course Added Successfully",parent=self.root)
                    self.show()
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to {str(ex)}")
        finally:
            cur.close()
            con.close()

    def update(self):
        con = get_connection()
        cur = con.cursor()
        try:
            if self.var_course.get()=="":
                messagebox.showerror("Error","Course Name required.",parent=self.root)
            else:
                cur.execute("SELECT * FROM course WHERE Name=%s",(self.var_course.get(),))
                row = cur.fetchone()
                if row==None:
                    messagebox.showerror("Error","Select Course from List",parent=self.root)
                else:
                    duration_value = self.var_duration.get() + " " + self.var_duration_unit.get()
                    cur.execute("UPDATE course SET Duration=%s,Charges=%s,Description=%s WHERE Name=%s",
                                (duration_value,
                                 self.var_charges.get(),
                                 self.txt_description.get("1.0",END),
                                 self.var_course.get()))
                    con.commit()
                    messagebox.showinfo("Success","Course Updated Successfully",parent=self.root)
                    self.show()
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to {str(ex)}")   
        finally:
            cur.close()
            con.close()

    def show(self):
        con = get_connection()
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM course")
            rows = cur.fetchall()
            self.CourseTable.delete(*self.CourseTable.get_children())
            for row in rows:
                self.CourseTable.insert('',END,values=row)
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to {str(ex)}")
        finally:
            cur.close()
            con.close()

    def search(self):
        con = get_connection()
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM course WHERE Name LIKE %s",(f"%{self.var_search.get()}%",))
            rows = cur.fetchall()
            self.CourseTable.delete(*self.CourseTable.get_children())
            for row in rows:
                self.CourseTable.insert('',END,values=row)
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to {str(ex)}")
        finally:
            cur.close()
            con.close()

if __name__ == "__main__":
    root = Tk()
    obj = CourseClass(root)
    root.mainloop()
