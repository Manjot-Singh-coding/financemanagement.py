from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from tkinter.filedialog import askopenfilename
import os
import pymysql
from tkinter.ttk import Combobox , Treeview
from tkcalendar import DateEntry
from PIL import Image, ImageTk
from details import *
class Occupationclass:
    defaultname = "default.jpg"  # make sure this file exists in student_images/
    def __init__(self,pwindow):
        self.window=Toplevel(pwindow)
        self.window.title("Investment Details")
        w=self.window.winfo_screenwidth()
        h=self.window.winfo_screenheight()
        s_w1=w-200
        s_w2=h-180
        self.window.minsize(s_w1,s_w2)
        self.window.geometry("%dx%d+%d+%d"%(s_w1,s_w2,160,100))
        mycolor1='#317D85'
        mycolor2='#E8EFEC'
        mycolor3='#121E1A'
        mycolor4='#3DD6C7'
        myfont1=('cambria',12)
        self.window.config(background=mycolor4)
        self.profit_map = {
            'Bank': 2.5,
            'FD': 7.5,
            'SHARE MARKET': 12.0,
            'PROPERTY': 15.0,
            'GOLD': 20.0,
            'DEBENTURES': 9.0
        }

        self.hdlbl = Label(self.window, text="Investment Details",background=mycolor1, foreground=mycolor4,
                           font=('Cambria', 30, 'bold'), borderwidth=5)

        self.L1 = Label(self.window, text="Occupation", background=mycolor3, foreground=mycolor2, font=myfont1)
        self.L2 = Label(self.window,text="Category",background=mycolor3,foreground=mycolor2,font=myfont1)
        self.L3 = Label(self.window,text="Your Investment",background=mycolor3,foreground=mycolor2,font=myfont1)
        self.L4 = Label(self.window,text="Investment Options",background=mycolor3,foreground=mycolor2,font=myfont1)
        self.L5 = Label(self.window,text="Profit Percentage",background=mycolor3,foreground=mycolor2,font=myfont1)
        self.L6 = Label(self.window,text="Final Income",background=mycolor3,foreground=mycolor2,font=myfont1)
        self.L7 = Label(self.window, text="Name", background=mycolor3,
                        foreground=mycolor2, font=myfont1)


        self.e1 = Entry(self.window, font=myfont1)
        self.v1 = StringVar()
        self.c1 = Combobox(self.window,values=['General','SC','ST','OBC','ESM'],textvariable=self.v1, font=myfont1)
        self.e3 = Entry(self.window, font=myfont1)
        self.e3.bind("<KeyRelease>",self.update_profit_field)

        self.v2 = StringVar()
        self.c2 = Combobox(self.window,values=['Bank','FD','SHARE MARKET','PROPERTY','GOLD','DEBENTURES'],textvariable=self.v2,font=myfont1)

        self.c2.bind("<<ComboboxSelected>>",self.update_profit_field)
        self.e5 = Entry(self.window, font=myfont1)
        self.e6 = Entry(self.window, font=myfont1)
        self.e7 = Entry(self.window, font=myfont1)




        self.mytable = Treeview(self.window, columns=['c1', 'c2', 'c3', 'c4', 'c5', 'c6','c7'], height=15)
        self.mytable.heading('c1', text="Occupation")
        self.mytable.heading('c2', text="Category")
        self.mytable.heading('c3', text="Invested Rs")
        self.mytable.heading('c4', text="Investment Options")
        self.mytable.heading('c5', text="Profit Percentage")
        self.mytable.heading('c6', text="Final Income")
        self.mytable.heading('c7', text="Name")

        self.mytable['show'] = 'headings'
        self.mytable.column('c1', width=100, anchor='center')
        self.mytable.column('c2', width=100, anchor='center')
        self.mytable.column('c3', width=100, anchor='center')
        self.mytable.column('c4', width=100, anchor='center')
        self.mytable.column('c5', width=100, anchor='center')
        self.mytable.column('c6', width=100, anchor='center')
        self.mytable.column('c7', width=100, anchor='center')
        self.mytable.bind("<ButtonRelease-1>", lambda e: self.getSelectedRow())

        self.b1 = Button(self.window, text="Save", background=mycolor3, foreground=mycolor2, font=myfont1,command=self.saveData)
        self.b2 = Button(self.window,text="Update", background=mycolor3, foreground=mycolor2, font=myfont1,command=self.updateData)
        self.b3 = Button(self.window,text="Delete",background=mycolor3,foreground=mycolor2,font=myfont1,command=self.deleteData)
        self.b4 = Button(self.window,text="Reset",background=mycolor3,foreground=mycolor2,font=myfont1,command=self.clearpage)
        self.b5 = Button(self.window,text="Fetch",background=mycolor3,foreground=mycolor2,font=myfont1,command=self.fetchData)
        self.b6 = Button(self.window,text="Search",background=mycolor3,foreground=mycolor2,font=myfont1,command=self.searchData)

        x1, y1 = 100, 80
        xdiff = 150
        ydiff = 50
        self.hdlbl.place(x=0, y=0, height=70, width=s_w1+250 )


        self.L1.place(x=x1, y=y1)
        self.e1.place(x=x1 + xdiff, y=y1)

        self.mytable.place(x=x1+xdiff+xdiff+160,y=80)

        y1 += ydiff
        self.L2.place(x=x1, y=y1)
        self.c1.place(x=x1 + xdiff, y=y1)
        self.b6.place(x=x1+xdiff+xdiff+50,y=y1,width=100,height=25)

        y1 += ydiff
        self.L3.place(x=x1, y=y1)
        self.e3.place(x=x1 + xdiff, y=y1)
        y1 += ydiff
        self.L4.place(x=x1, y=y1)
        self.c2.place(x=x1 + xdiff, y=y1)

        y1 += ydiff
        self.L5.place(x=x1, y=y1)
        self.e5.place(x=x1 + xdiff, y=y1)
        y1 += ydiff
        self.L6.place(x=x1, y=y1)
        self.e6.place(x=x1 + xdiff, y=y1)
        y1 += ydiff
        y1 += ydiff
        self.L7.place(x=x1, y=y1)
        self.e7.place(x=x1 + xdiff, y=y1)
        self.b5.place(x=x1 + xdiff + xdiff + 50, y=y1, width=100, height=25)
        y1 += ydiff

        self.b1.place(x=x1,y=y1,width=150,height=40)
        self.b2.place(x=x1 + xdiff + 50, y=y1, width=150, height=40)
        y1 += ydiff
        self.b3.place(x=x1, y=y1, width=150, height=40)
        self.b4.place(x=x1 + xdiff + 50, y=y1, width=150, height=40)


        # --------- call required functions --------
        self.databaseConnection()
        self.clearpage()
        self.window.mainloop()

    def update_profit_field(self, event=None):
        investment_type = self.v2.get()
        profit_percent = self.profit_map.get(investment_type, 0)

        self.e5.config(state='normal')
        self.e5.delete(0, END)
        self.e5.insert(0, f"{profit_percent:.2f}")
        self.e5.config(state='readonly')
        try:
            a=float(self.e3.get())
            b=a + (a*profit_percent/100)
            print(b)
            self.e6.config(state='normal')
            self.e6.delete(0, END)
            self.e6.insert(0, f"{b:.2f}")
            self.e6.config(state='readonly')
        except ValueError:
            self.e6.config(state='normal')
            self.e6.delete(0, END)
            self.e6.insert(0, "")
            self.e6.config(state='readonly')


    def databaseConnection(self):
            try:
                self.conn = pymysql.connect(host=myhost, user=myuser, password=mypassword, db=mydb)
                self.curr = self.conn.cursor()
            except Exception as e:
                 messagebox.showerror("Database Error", "Error while connecting with database : \n" + str(e),parent=self.window)

    def is_number(self, value):
        try:
            float(value)
            return True
        except ValueError:
            return False

    def saveData(self):
        if self.validationcheck()==False:
             return

        try:
             qry = "insert into occupationtable values(%s,%s,%s,%s,%s,%s,%s)"
             rowcount = self.curr.execute(qry, (self.e1.get(), self.v1.get(),self.e3.get(), self.v2.get(), self.e5.get(),self.e6.get(),self.e7.get()))
             self.conn.commit()
             if rowcount == 1:

                 messagebox.showinfo("Success", "Data saved successfully", parent=self.window)
                 self.clearpage()
             else:
                  messagebox.showwarning("Failure", "Data not saved successfully", parent=self.window)
        except Exception as e:
             messagebox.showerror("Query Error","Error while executing query : \n"+str(e),parent=self.window)

    def updateData(self):
        if self.validationcheck()==False:
             return
        try:
            qry = "UPDATE occupationtable SET occupation=%s, annualincome=%s, investmentoptions=%s, profitpercentage=%s, finalincome=%s , category=%s  WHERE name=%s"

            rowcount = self.curr.execute(qry, (self.e1.get(), self.e3.get(), self.v2.get(),
                                       self.e5.get(), self.e6.get(), self.v1.get(),self.e7.get()))
            self.conn.commit()
            if rowcount == 1:
                messagebox.showinfo("Success", "Data Updated successfully", parent=self.window)
                self.clearpage()
            else:
                 messagebox.showwarning("Failure", "Data not updated successfully", parent=self.window)
        except Exception as e:
             messagebox.showerror("Query Error", "Error while executing query : \n" + str(e), parent=self.window)
    def deleteData(self):
        ans=messagebox.askquestion("Confirmation","Are you sure to delete ? ",parent=self.window)
        if ans=="yes":
             try:
                 qry = "delete from occupationtable where name=%s"

                 rowcount = self.curr.execute(qry, (self.e7.get(),))
                 self.conn.commit()
                 if rowcount == 1:

                     messagebox.showinfo("Success", "Data Deleted successfully", parent=self.window)
                     self.clearpage()
                 else:
                     messagebox.showwarning("Failure", "Data not deleted successfully", parent=self.window)
             except Exception as e:
                 messagebox.showerror("Query Error", "Error while executing query : \n" + str(e),parent=self.window)
    def getSelectedRow(self):
         id = self.mytable.focus()
         print("Id = ",id)
         rowdata = self.mytable.item(id)
         print("Row Data = ",rowdata)
         rowvalues = rowdata['values']
         print("Row Values = ",rowvalues)
         col1 = rowvalues[0]
         print("Column 1 = ",col1)
         self.fetchData(col1)


    def fetchData(self,pkcol=None):
            if pkcol==None:
                name = self.e7.get()

            else:
                name = pkcol
            try:
                qry = "SELECT * FROM occupationtable WHERE name = %s"

                rowcount = self.curr.execute(qry , name)
                data = self.curr.fetchone()
                print("Fetched Data = " , data)
                self.clearpage()
                if data:
                    self.e1.config(state='normal')
                    self.e1.insert(0,data[0])

                    self.v1.set(data[1])
                    self.e3.config(state='normal')
                    self.e3.insert(0,data[2])
                    self.e3.config(state='normal')
                    self.v2.set(data[3])
                    self.e5.insert(0,data[4])
                    self.e6.insert(0,data[5])
                    self.e7.insert(0,data[6])

                else:
                    messagebox.showwarning("Empty","No Record Found",parent=self.window)
            except Exception as e:
                messagebox.showerror("Query Error","Error while executing query : \n"+str(e),parent=self.window)


    def clearpage(self):
            self.e1.delete(0, END)
            self.v1.set(None)
            self.e3.delete(0, END)
            self.v2.set(None)
            self.e5.delete(0, END)
            self.e6.delete(0, END)
            self.e7.delete(0, END)
            #self.c1.set(self.c1_msg)

            self.searchData()
    def searchData(self):
            try:
                qry = "select * from occupationtable where name like %s"
                rowcount = self.curr.execute(qry, (self.e7.get() + "%"))
                data = self.curr.fetchall()
                # print(data)
                self.mytable.delete(*self.mytable.get_children())  # clear rows of table
                if data:
                    for row in data:
                        self.mytable.insert("", END, values=row)
                else:
                    messagebox.showwarning("Empty", "No Record Found", parent=self.window)
            except Exception as e:
                messagebox.showerror("Query Error", "Error while executing query : \n" + str(e), parent=self.window)
    def validationcheck(self):
            if len(self.e1.get())<1:
                messagebox.showwarning("Validation","Enter proper Occupation",parent=self.window)
                return False
            elif self.v1.get()=='Choose Category' :
                messagebox.showwarning("Validation","Choose Category",parent=self.window)
                return False
            elif not self.is_number(self.e3.get()):

                messagebox.showwarning("Validation", "Enter Proper Number", parent=self.window)
                return False
            elif self.v2.get()=='Choose Investment' :
                messagebox.showwarning("Validation","Select Where you want to invest",parent=self.window)
                return False
            elif not self.is_number(self.e5.get()):

                messagebox.showwarning("Validation","Enter Proper Number",parent=self.window)
                return False
            elif not self.is_number(self.e6.get()):

                messagebox.showwarning("Validation", "Enter proper Number", parent=self.window)
                return False
            elif len(self.e7.get())<1:
                messagebox.showwarning("Validation","Enter Proper Name", parent=self.window)

            return True


if __name__ == '__main__':
    dummy = Tk()
    Occupationclass(dummy)
    dummy.mainloop()