import os
from tkinter import *
from tkinter import messagebox
from tkinter.ttk import Combobox, Treeview

from unicodedata import category

from details import *
import pymysql

from printoutpage import my_cust_PDF


class Record3Class:
    def __init__(self, pwindow):
        self.window = Toplevel(pwindow)
        self.window.title("Record By Category")
        # ---------- settings ----------------
        w = self.window.winfo_screenwidth()
        h = self.window.winfo_screenheight()

        s_w1 = w - 200
        s_h1 = h - 180
        self.window.minsize(s_w1, s_h1)
        #self.window.maxsize(s_w1, s_h1)
        self.window.geometry("%dx%d+%d+%d" % (s_w1, s_h1, 160, 100))  # w,h,x,y,

        # --------------------------------------------------

        mycolor1 = '#bad1e8'
        mycolor2 = 'black'
        mycolor3 = '#6A89A7'
        myfont1 = 'Cambria', 12
        self.window.config(background=mycolor1)

        self.hdlbl = Label(self.window, text="Record By Category", background=mycolor3, foreground=mycolor1,
                           font=('Cambria', 30, 'bold'), relief='groove', borderwidth=5)


        self.v3 =StringVar()
        self.c2 = Combobox(self.window,textvariable=self.v3,font=myfont1,state='readonly')
        self.c2.bind("<<ComboboxSelected>>",lambda e: self.getAllData())

        #----------- Table -----------------------------

        self.mytable = Treeview(self.window,columns=['c1','c2','c3','c4','c5','c6','c7','c8'],height=20)
        self.mytable.heading('c1',text="Roll no")
        self.mytable.heading('c2',text="Name")
        self.mytable.heading('c3',text="Phone")
        self.mytable.heading('c4',text="Gender")
        self.mytable.heading('c5',text="DOB")
        self.mytable.heading('c6',text="Address")
        self.mytable.heading('c7',text="Occupation")
        self.mytable.heading('c8',text="Category")
        self.mytable['show']='headings'
        self.mytable.column('c1',width=150,anchor='center')
        self.mytable.column('c2',width=150,anchor='center')
        self.mytable.column('c3',width=120,anchor='center')
        self.mytable.column('c4',width=120,anchor='center')
        self.mytable.column('c5',width=120,anchor='center')
        self.mytable.column('c6',width=200,anchor='center')
        self.mytable.column('c7',width=150,anchor='center')
        self.mytable.column('c8',width=150,anchor='center')


        # ---------------- Buttons ------------------------
        self.b1 = Button(self.window, text="Print", background=mycolor3, foreground=mycolor1, font=myfont1,
                         command=self.getprintout)

        # ---------- placements -----------------

        x1, y1 = 100, 80
        xdiff = 150
        ydiff = 50

        self.hdlbl.place(x=0, y=0, height=70, width=s_w1+250)

        self.c2.place(x=x1,y=y1)
        y1+=ydiff
        self.mytable.place(x=x1,y=y1)
        y1=y1+450
        self.b1.place(x=x1+500, y=y1, height=40, width=200)



        # --------- call required functions --------
        self.databaseConnection()
        self.getAllCategory()
        self.window.mainloop()

    def getprintout(self):
        pdf = my_cust_PDF()
        headings = ['Aadharno', 'Name', 'Phone No', 'Gender', 'DOB', 'Address', 'Occupation', 'Category']


        pdf.content(f"Members Record By Category {self.v3.get()}", headings,self.pdata)

        pdf.output('pdf_file1.pdf')
        os.system('explorer.exe "pdf_file1.pdf"')

    def databaseConnection(self):
        try:
            self.conn = pymysql.connect(host=myhost, user=myuser, password=mypassword, db=mydb)
            self.curr = self.conn.cursor()
        except Exception as e:
            messagebox.showerror("Database Error", "Error while connecting with database : \n" + str(e),
                                 parent=self.window)


    def getAllData(self):
        try:
            qry = "select * from register where Category=%s"
            rowcount = self.curr.execute(qry,(self.v3.get(),))
            data = self.curr.fetchall()

            print("Selected Category =", self.v3.get())

            self.mytable.delete(*self.mytable.get_children())

            print("Fetched Data from DB:", data)

            print(data)
            self.pdata=[]
            if data:
                for row in data:

                    myrow = [row[0],row[1],row[2],row[3],row[4],row[5],row[6],row[7]]
                    #self.pdata.append(myrow)
                    #or
                    self.pdata.append(row[:-1])
                    self.mytable.insert("",END,values=row)
            else:
                messagebox.showwarning("Empty","No Record Found",parent=self.window)

        except Exception as e:
            messagebox.showerror("Query Error","Error while executing query : \n"+str(e),parent=self.window)

    def getAllCategory(self):
        try:
            qry = "select * from register"
            rowcount = self.curr.execute(qry)
            data = self.curr.fetchall()
            self.ocplist = []
            if data:
                if data not in self.ocplist:
                    self.c2_msg = "Choose Occupation"
                    for row in data:
                        self.ocplist.append(row[7])
                else:
                    self.c2_msg = "No Occupation"
            self.c2.config(values=self.ocplist)

        except Exception as e:
            messagebox.showerror("Query Error", "Error while executing query : \n" + str(e), parent=self.window)



# ----------for  testing ----------
if __name__ == '__main__':
    dummy = Tk()
    Record3Class(dummy)
    dummy.mainloop()