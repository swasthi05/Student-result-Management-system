from tkinter import *
from PIL import Image, ImageTk
import mysql.connector
from tkinter import ttk, messagebox
import os

class login_window:
    def __init__(self, root):
        self.root = root
        self.root.title("Login Window")
        self.root.geometry("1350x700+0+0")
        self.root.config(bg="#021e2f")

        #========frame=========
        login_frame = Frame(self.root, bg="white")
        login_frame.place(x=250, y=100, width=800, height=500)

        title = Label(login_frame, text="LOGIN HERE", font=("times new roman", 30, "bold"), bg="white", fg="#08A3D2").place(x=250, y=50)

        email = Label(login_frame, text="EMAIL ADDRESS", font=("times new roman", 15, "bold"), bg="white", fg="#111112").place(x=150, y=150)
        self.txt_email = Entry(login_frame, font=("times new roman", 15, "bold"), bg="lightgray")
        self.txt_email.place(x=150, y=180, width=350, height=35)

        pass_ = Label(login_frame, text="PASSWORD", font=("times new roman", 15, "bold"), bg="white", fg="#111112").place(x=150, y=250)
        self.txt_pass_ = Entry(login_frame, font=("times new roman", 15, "bold"), bg="lightgray", show="*")
        self.txt_pass_.place(x=150, y=280, width=300, height=35)

        self.btn_show_pw = Button(login_frame, text="Show", command=self.toggle_password)
        self.btn_show_pw.place(x=460, y=280, width=40, height=35)

        btn_reg = Button(login_frame, text="Register new Account?", command=self.register_window, font=("times new roman", 14), bg="white", bd=0, fg="#D92F7E", cursor="hand2").place(x=150, y=320)
        btn_forget = Button(login_frame, text="Forget Password?", command=self.forget_password_window, font=("times new roman", 14), bg="white", bd=0, fg="#931111", cursor="hand2").place(x=350, y=320)
        btn_login = Button(login_frame, text="Login", font=("times new roman", 20, "bold"), fg="white", bd=0, bg="#B00857", cursor="hand2", command=self.login).place(x=150, y=380, width=180, height=40)

    # Show/Hide password for login
    def toggle_password(self):
        if self.txt_pass_.cget('show') == '':
            self.txt_pass_.config(show='*')
            self.btn_show_pw.config(text='Show')
        else:
            self.txt_pass_.config(show='')
            self.btn_show_pw.config(text='Hide')

    #=======forget password=========
    def reset(self):
        self.cmb_quest.current(0)
        self.txt_new_pass.delete(0, END)
        self.txt_answer.delete(0, END)
        self.txt_pass_.delete(0, END)
        self.txt_email.delete(0, END)

    def forget_password(self):
        if self.txt_email.get() == "" or self.cmb_quest.get() == "" or self.txt_answer.get() == "" or self.txt_new_pass.get() == "":
            messagebox.showerror("Error", "All fields are required", parent=self.root2)
        else:
            try:
                con = mysql.connector.connect(host="localhost", user="root", password="", database="rms")
                cur = con.cursor()
                cur.execute("SELECT * FROM employee WHERE email=%s AND question=%s AND answer=%s", (self.txt_email.get(), self.cmb_quest.get(), self.txt_answer.get()))
                row = cur.fetchone()
                if row == None:
                    messagebox.showerror("Error", "Incorrect security question or answer", parent=self.root2)
                else:
                    cur.execute("UPDATE employee SET password=%s WHERE email=%s", (self.txt_new_pass.get(), self.txt_email.get()))
                    con.commit()
                    con.close()
                    messagebox.showinfo("Success", "Your password has been reset. Please login with new password", parent=self.root2)
                    self.reset()
                    self.root2.destroy()
            except mysql.connector.Error as es:
                messagebox.showerror("Error", f"Error Due to: {str(es)}", parent=self.root)

    def forget_password_window(self):
        if self.txt_email.get() == "":
            messagebox.showerror("Error", "Please enter the email address to reset your password", parent=self.root)
        else:
            try:
                con = mysql.connector.connect(host="localhost", user="root", password="", database="rms")
                cur = con.cursor()
                cur.execute("SELECT * FROM employee WHERE email=%s", (self.txt_email.get(),))
                row = cur.fetchone()
                if row == None:
                    messagebox.showerror("Error", "Please enter a valid email address", parent=self.root)
                else:
                    con.close()
                    self.root2 = Toplevel()
                    self.root2.title("Forget Password")
                    self.root2.geometry("350x400+495+150")
                    self.root2.config(bg="white")
                    self.root2.focus_force()
                    self.root2.grab_set()

                    Label(self.root2, text="Forget Password", font=("times new roman", 20, "bold"), bg="white", fg="red").place(x=0, y=10, relwidth=1)

                    Label(self.root2, text="Security Question", font=("times new roman", 15, "bold"), bg="lightyellow", fg="black").place(x=50, y=100)
                    self.cmb_quest = ttk.Combobox(self.root2, font=("times new roman", 15), state='readonly', justify=CENTER)
                    self.cmb_quest['values'] = ("Select", "Your First Pet Name", "Your Birth Place", "Your BestFriend Name")
                    self.cmb_quest.place(x=50, y=130, width=250)
                    self.cmb_quest.current(0)

                    Label(self.root2, text="Answer", font=("times new roman", 15, "bold"), bg="lightyellow", fg="black").place(x=50, y=180)
                    self.txt_answer = Entry(self.root2, font=("times new roman", 15), bg="lightgray")
                    self.txt_answer.place(x=50, y=210, width=250)

                    Label(self.root2, text="New Password", font=("times new roman", 15, "bold"), bg="lightyellow", fg="black").place(x=50, y=260)
                    self.txt_new_pass = Entry(self.root2, font=("times new roman", 15), bg="lightgray", show="*")
                    self.txt_new_pass.place(x=50, y=290, width=200)

                    self.btn_show_new_pass = Button(self.root2, text="Show", command=self.toggle_new_password)
                    self.btn_show_new_pass.place(x=260, y=290, width=40)

                    Button(self.root2, text="Reset Password", command=self.forget_password, bg="green", fg="white", font=("times new roman", 15, "bold")).place(x=90, y=330)
            except mysql.connector.Error as es:
                messagebox.showerror("Error", f"Error Due to: {str(es)}", parent=self.root)

    # Show/Hide password for new password
    def toggle_new_password(self):
        if self.txt_new_pass.cget('show') == '':
            self.txt_new_pass.config(show='*')
            self.btn_show_new_pass.config(text='Show')
        else:
            self.txt_new_pass.config(show='')
            self.btn_show_new_pass.config(text='Hide')

    #==== OPEN REGISTER WINDOW PROPERLY ====
    def register_window(self):
        self.root.destroy()
        import Register  # make sure file is register.py
        root = Tk()
        obj = Register.Register(root)
        root.mainloop()

    #==========login======================
    def login(self):
        if self.txt_email.get() == "" or self.txt_pass_.get() == "":
            messagebox.showerror("Error", "All fields are required", parent=self.root)
        else:
            try:
                con = mysql.connector.connect(host="localhost", user="root", password="", database="rms")
                cur = con.cursor()
                cur.execute("SELECT * FROM employee WHERE email=%s AND password=%s", (self.txt_email.get(), self.txt_pass_.get()))
                row = cur.fetchone()
                if row == None:
                    messagebox.showerror("Error", "Invalid USERNAME & PASSWORD", parent=self.root)
                else:
                    messagebox.showinfo("Success", f"WELCOME: {self.txt_email.get()}", parent=self.root)
                    self.root.destroy()
                    os.system("python dashboard.py")
                con.close()
            except mysql.connector.Error as es:
                messagebox.showerror("Error", f"Error Due to: {str(es)}", parent=self.root)


root = Tk()
obj = login_window(root)
root.mainloop()
