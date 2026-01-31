import os
from tkinter import *
from tkinter import messagebox
from tkinter.ttk import Combobox, Treeview

from details import *
import pymysql

from printoutpage import my_cust_PDF


class Record5Class:
    def __init__(self, pwindow):
        self.window = Toplevel(pwindow)
        self.window.title("Investment Record")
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

        self.hdlbl = Label(self.window, text="Investment Record", background=mycolor3, foreground=mycolor1,
                           font=('Cambria', 30, 'bold'), relief='groove', borderwidth=5)

        #----------- Table -----------------------------

        self.mytable = Treeview(self.window,columns=['c1','c2','c3','c4','c5','c6','c7'],height=20)
        self.mytable.heading('c1',text="Occupation")
        self.mytable.heading('c2',text="Category")
        self.mytable.heading('c3',text="Your Investment")
        self.mytable.heading('c4',text="Investment Options")
        self.mytable.heading('c5',text="Profit Percentage")
        self.mytable.heading('c6',text="finalincome")
        self.mytable.heading('c7',text="Name")
        self.mytable['show']='headings'
        self.mytable.column('c1',width=120,anchor='center')
        self.mytable.column('c2',width=150,anchor='center')
        self.mytable.column('c3',width=120,anchor='center')
        self.mytable.column('c4',width=120,anchor='center')
        self.mytable.column('c5',width=120,anchor='center')
        self.mytable.column('c6',width=200,anchor='center')
        self.mytable.column('c7',width=150,anchor='center')


        # ---------------- Buttons ------------------------
        self.b1 = Button(self.window, text="Print", background=mycolor3, foreground=mycolor1, font=myfont1,
                         command=self.getprintout)

        # ---------- placements -----------------

        x1, y1 = 100, 80
        xdiff = 150
        ydiff = 50

        self.hdlbl.place(x=0, y=0, height=70, width=s_w1+250)

        self.mytable.place(x=x1,y=y1)
        y1=y1+450
        self.b1.place(x=x1+500, y=y1, height=40, width=200)



        # --------- call required functions --------
        self.databaseConnection()
        self.getAllData()
        self.window.mainloop()

    def getprintout(self):
        pdf = my_cust_PDF()
        headings = [ 'Occupation', 'Category', 'Your Investment', 'Investment Options', 'Profit Percentage', 'Final Income', 'Name']


        pdf.content("Investment Record", headings, self.pdata)

        pdf.output('pdf_file1.pdf')
        os.system('explorer.exe "pdf_file1.pdf"')

    def databaseConnection(self):
        try:
            self.conn = pymysql.connect(host=myhost, user=myuser, password=mypassword, db=mydb)
            self.curr = self.conn.cursor()
        except Exception as e:
            messagebox.showerror("Database Error", "Error while connecting with database : \n" + str(e),parent=self.window)

    def getAllData(self):
        try:
            qry = "select * from occupationtable"
            rowcount = self.curr.execute(qry)
            data = self.curr.fetchall()
            # print(data)
            self.pdata=[]
            total_investment = 0
            if data:
                for row in data:
                    if len(row) >= 7:
                        myrow = [row[0],row[1],row[2],row[3],row[4],row[5],row[6]]
                        self.pdata.append(myrow)
                        try:
                            total_investment += float(row[2])
                        except:
                            pass
                    #or
                    # self.pdata.append(row[:-1])
                    self.mytable.insert("",END,values=row)

            else:
                messagebox.showwarning("Empty","No Record Found",parent=self.window)
            messagebox.showinfo("Total Investment", f"Total of Your Investment: ₹ {total_investment:.2f}",parent=self.window)
        except Exception as e:
            messagebox.showerror("Query Error","Error while executing query : \n"+str(e),parent=self.window)

# ----------for  testing ----------
if __name__ == '__main__':
    dummy = Tk()
    Record5Class(dummy)
    dummy.mainloop()