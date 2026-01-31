from tkinter import *
from tkinter import messagebox
from tkinter.filedialog import askopenfilename
from tkinter.ttk import Combobox, Treeview
from PIL import Image,ImageTk
from clients import *
from details import *
import pymysql
class ChangePasswordClass:
    def __init__(self,pwindow,un):
        self.uname='username'
        self.window = Toplevel(pwindow)
        self.window.title("Change Password")
        #---------- settings ----------------
        w  = self.window.winfo_screenwidth()
        h  = self.window.winfo_screenheight()

        s_w1 = w-200
        s_h1 = h-180
        self.window.minsize(s_w1,s_h1)
       # self.window.maxsize(s_w1,s_h1)
        self.window.geometry("%dx%d+%d+%d"%(s_w1,s_h1,160,100)) #w,h,x,y,

        #--------------------------------------------------

        mycolor1 = '#bad1e8'
        mycolor2='black'
        mycolor3='#6A89A7'
        myfont1='Cambria',12
        self.window.config(background=mycolor1)

        self.hdlbl= Label(self.window,text="Change Password",background=mycolor3,foreground=mycolor1,font=('Cambria',30,'bold'),relief='groove',borderwidth=5)

        self.L1 = Label(self.window,text="Current password",background=mycolor1,foreground=mycolor2,font=myfont1)
        self.L2 = Label(self.window,text="New Password",background=mycolor1,foreground=mycolor2,font=myfont1)
        self.L3 = Label(self.window,text="Confirm Password",background=mycolor1,foreground=mycolor2,font=myfont1)

        self.e1=Entry(self.window,font=myfont1,show="*")
        self.e2 = Entry(self.window,font=myfont1,show="*")
        self.e3 =Entry(self.window,font=myfont1,show="*")


        # ---------------- Buttons ------------------------
        self.b2 = Button(self.window,text="Change",background=mycolor3,foreground=mycolor1,font=myfont1,command=self.updateData)
        self.b4 = Button(self.window,text="Reset",background=mycolor3,foreground=mycolor1,font=myfont1,command=self.clearpage)
        # ---------- placements -----------------

        x1,y1 = 10,80
        xdiff = 150
        ydiff = 50

        self.hdlbl.place(x=0,y=0,height=70,width=s_w1)

        self.L1.place(x=x1,y=y1)
        self.e1.place(x=x1+xdiff,y=y1)
        y1+=ydiff
        self.L2.place(x=x1,y=y1)
        self.e2.place(x=x1+xdiff,y=y1)
        y1+=ydiff
        self.L3.place(x=x1,y=y1)
        self.e3.place(x=x1+xdiff,y=y1)


        y1+=ydiff
        self.b4.place(x=x1,y=y1,width=150,height=40)
        self.b2.place(x=x1+xdiff+50,y=y1,width=150,height=40)

        # --------- call required functions --------
        self.databaseConnection()
        self.clearpage()
        self.window.mainloop()

    def databaseConnection(self):
        try:
            self.conn = pymysql.connect(host=myhost, user=myuser, password=mypassword, db=mydb)
            self.curr = self.conn.cursor()
        except Exception as e:
            messagebox.showerror("Database Error","Error while connecting with database : \n"+str(e),parent=self.window)

    def updateData(self):
        if self.validationcheck()==False:
            return # stop this function now
        if self.e3.get()!=self.e2.get():
            messagebox.showwarning("Failure", "Confirm Password Carefully", parent=self.window)
            return
        try:
            qry = "update user set password=%s where username=%s and password=%s"
            rowcount = self.curr.execute(qry , (self.e2.get(),self.uname,self.e1.get()))
            self.conn.commit()
            if rowcount==1:

                messagebox.showinfo("Success","Password Changed successfully",parent=self.window)
                self.clearpage()
            else:
                messagebox.showwarning("Failure","Wrong Current Password ",parent=self.window)

        except Exception as e:
            messagebox.showerror("Query Error","Error while executing query : \n"+str(e),parent=self.window)
        print(mypassword)
    def clearpage(self):
        self.e1.delete(0,END)
        self.e2.delete(0,END)
        self.e3.delete(0,END)
    def validationcheck(self):
        if not self.e1.get().isdigit():
            messagebox.showwarning("Validation", "Enter proper Password", parent=self.window)
            return False
        elif not self.e2.get().isdigit():
            messagebox.showwarning("Validation", "Enter proper Password", parent=self.window)
            return False
        elif not self.e3.get().isdigit():
            messagebox.showwarning("Validation", "Enter proper Password", parent=self.window)
            return False
        return True
