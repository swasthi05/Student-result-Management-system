from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk, messagebox
import mysql.connector
import os

class Register:
    def __init__(self, root):
        self.root = root
        self.root.title("Registration Window")
        self.root.geometry("1350x700+0+0")

        # === Background Image ===
        self.bg_img = Image.open("image/bg.jpg")
        self.bg_img = self.bg_img.resize((1350, 700), Image.LANCZOS)
        self.bg_img = ImageTk.PhotoImage(self.bg_img)
        Label(self.root, image=self.bg_img).place(x=0, y=0)

        # === Left Image ===
        self.left_img = Image.open("image/login.jpg")
        self.left_img = self.left_img.resize((400, 500), Image.LANCZOS)
        self.left_img = ImageTk.PhotoImage(self.left_img)
        Label(self.root, image=self.left_img).place(x=80, y=100)

        # === Registration Frame ===
        frame1 = Frame(self.root, bg="lightyellow")
        frame1.place(x=480, y=100, width=700, height=504)

        # Title
        Label(frame1, text="REGISTER HERE", font=("times new roman", 20, "bold"), bg="white", fg="green").place(x=50, y=30)

        # First Name
        Label(frame1, text="First Name", font=("times new roman", 15, "bold"), bg="lightyellow", fg="black").place(x=50, y=100)
        self.txt_fname = Entry(frame1, font=("times new roman", 15), bg="lightgray")
        self.txt_fname.place(x=50, y=130, width=250)

        # Last Name
        Label(frame1, text="Last Name", font=("times new roman", 15, "bold"), bg="lightyellow", fg="black").place(x=370, y=100)
        self.txt_lname = Entry(frame1, font=("times new roman", 15), bg="lightgray")
        self.txt_lname.place(x=370, y=130, width=250)

        # Contact Number (digits only)
        def validate_contact(P):
            return P.isdigit() and len(P) <= 10
        vcmd = (self.root.register(validate_contact), '%P')
        Label(frame1, text="Contact No.", font=("times new roman", 15, "bold"), bg="lightyellow", fg="black").place(x=50, y=170)
        self.txt_contact = Entry(frame1, font=("times new roman", 15), bg="lightgray", validate="key", validatecommand=vcmd)
        self.txt_contact.place(x=50, y=200, width=250)

        # Email
        Label(frame1, text="E-mail", font=("times new roman", 15, "bold"), bg="lightyellow", fg="black").place(x=370, y=170)
        self.txt_email = Entry(frame1, font=("times new roman", 15), bg="lightgray")
        self.txt_email.place(x=370, y=200, width=250)

        # Security Question
        Label(frame1, text="Security Question", font=("times new roman", 15, "bold"), bg="lightyellow", fg="black").place(x=50, y=240)
        self.cmb_quest = ttk.Combobox(frame1, font=("times new roman", 15), state='readonly', justify=CENTER)
        self.cmb_quest['values'] = ("Select", "Your First Pet Name", "Your Birth Place", "Your BestFriend Name")
        self.cmb_quest.place(x=50, y=270, width=250)
        self.cmb_quest.current(0)

        # Security Answer
        Label(frame1, text="Answer", font=("times new roman", 15, "bold"), bg="lightyellow", fg="black").place(x=370, y=240)
        self.txt_answer = Entry(frame1, font=("times new roman", 15), bg="lightgray")
        self.txt_answer.place(x=370, y=270, width=250)

        # Password
        Label(frame1, text="Password", font=("times new roman", 15, "bold"), bg="lightyellow", fg="black").place(x=50, y=310)
        self.txt_password = Entry(frame1, font=("times new roman", 15), bg="lightgray", show="*")
        self.txt_password.place(x=50, y=340, width=200)
        self.btn_show_pw = Button(frame1, text='Show', command=self.toggle_password)
        self.btn_show_pw.place(x=260, y=340, width=40)

        # Confirm Password
        Label(frame1, text="Confirm Password", font=("times new roman", 15, "bold"), bg="lightyellow", fg="black").place(x=370, y=310)
        self.txt_cpassword = Entry(frame1, font=("times new roman", 15), bg="lightgray", show="*")
        self.txt_cpassword.place(x=370, y=340, width=200)
        self.btn_show_cpw = Button(frame1, text='Show', command=self.toggle_cpassword)
        self.btn_show_cpw.place(x=580, y=340, width=40)

        # Terms & Conditions
        self.var_chk = IntVar()
        Checkbutton(frame1, text="I Agree the Terms & Conditions", variable=self.var_chk, onvalue=1, offvalue=0, bg="white", font=("times new roman", 12)).place(x=50, y=380)

        # Register Button
        Button(frame1, text='REGISTER NOW', font=("goudy old style", 15, 'bold'), bg="#DC0808", fg="white", cursor="hand2", command=self.register_data).place(x=50, y=420)

        # Sign-in Button
        Button(self.root, text='Sign In', font=("goudy old style", 15, 'bold'), bg="#92DAFE", fg="black", cursor="hand2", command=self.login_window).place(x=200, y=480, width=180)

    # Show/Hide Password
    def toggle_password(self):
        if self.txt_password.cget('show') == '*':
            self.txt_password.config(show='')
            self.btn_show_pw.config(text='Hide')
        else:
            self.txt_password.config(show='*')
            self.btn_show_pw.config(text='Show')

    def toggle_cpassword(self):
        if self.txt_cpassword.cget('show') == '*':
            self.txt_cpassword.config(show='')
            self.btn_show_cpw.config(text='Hide')
        else:
            self.txt_cpassword.config(show='*')
            self.btn_show_cpw.config(text='Show')

    # Open Login Window
    def login_window(self):
        self.root.destroy()
        os.system("python login.py")

    # Clear all fields
    def clear(self):
        self.txt_fname.delete(0, END)
        self.txt_lname.delete(0, END)
        self.txt_contact.delete(0, END)
        self.txt_email.delete(0, END)
        self.txt_answer.delete(0, END)
        self.txt_password.delete(0, END)
        self.txt_cpassword.delete(0, END)
        self.cmb_quest.current(0)
        self.var_chk.set(0)

    # Register Data with MySQL
    def register_data(self):
        # Strip inputs to avoid hidden spaces
        fname = self.txt_fname.get().strip()
        lname = self.txt_lname.get().strip()
        contact = self.txt_contact.get().strip()
        email = self.txt_email.get().strip().lower()  # lowercase for consistency
        question = self.cmb_quest.get().strip()
        answer = self.txt_answer.get().strip()
        password = self.txt_password.get().strip()
        cpassword = self.txt_cpassword.get().strip()

        if (fname=="" or email=="" or contact=="" 
            or question=="Select" or answer=="" 
            or password=="" or cpassword==""):
            messagebox.showerror("Error", "All fields are required", parent=self.root)
        elif len(contact) != 10:
            messagebox.showerror("Error", "Contact number must be exactly 10 digits", parent=self.root)
        elif password != cpassword:
            messagebox.showerror("Error", "Password & Confirm Password Should be same", parent=self.root)
        elif self.var_chk.get() == 0:
            messagebox.showerror("Error", "Please Agree our Terms & Conditions", parent=self.root)
        else:
            try:
                con = mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="",  
                    database="rms"
                )
                cur = con.cursor()
                cur.execute("SELECT * FROM employee WHERE email=%s", (email,))
                row = cur.fetchone()
                if row != None:
                    messagebox.showerror("Error", "User already exists, try another email", parent=self.root)
                else:
                    cur.execute("INSERT INTO employee (f_name,l_name,contact,email,question,answer,password) VALUES (%s,%s,%s,%s,%s,%s,%s)",
                                (fname, lname, contact, email, question, answer, password))
                    con.commit()  # Important: save changes
                    con.close()
                    messagebox.showinfo("Success", "Register Successful", parent=self.root)
                    self.clear()
                    self.login_window()
            except mysql.connector.Error as es:
                messagebox.showerror("Error", f"Error due to: {str(es)}", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = Register(root)
    root.mainloop()


