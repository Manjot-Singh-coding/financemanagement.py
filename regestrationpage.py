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
from occupation import Occupationclass


class Registerclass:
    defaultname = "default.jpg"  # make sure this file exists in student_images/
    def __init__(self,pwindow):
        self.window=Toplevel(pwindow)
        self.window.title("Register")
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
        myfont1=('Times New Roman',14)
        self.window.config(background=mycolor4)
        self.hdlbl = Label(self.window, text="Registration Page",background=mycolor1, foreground=mycolor4,
                           font=('Cambria', 30, 'bold'), borderwidth=5)
        self.L1 = Label(self.window, text='Aadharno', background=mycolor3, foreground=mycolor2, font=myfont1)

        self.L2 = Label(self.window, text="Name", background=mycolor3,
                        foreground=mycolor2, font=myfont1)
        self.L3 = Label(self.window, text="Phone", background=mycolor3,
                        foreground=mycolor2, font=myfont1)
        self.L4 = Label(self.window, text="Gender", background=mycolor3, foreground=mycolor2, font=myfont1)
        self.L5 = Label(self.window, text="DOB", background=mycolor3, foreground=mycolor2, font=myfont1)
        self.L6 = Label(self.window, text="Address", background=mycolor3, foreground=mycolor2, font=myfont1)
        self.L7 = Label(self.window, text="Occupation", background=mycolor3, foreground=mycolor2, font=myfont1)
        self.L8 = Label(self.window, text="Category", background=mycolor3, foreground=mycolor2, font=myfont1)



        self.e1 = Entry(self.window, font=myfont1)
        self.e2 = Entry(self.window, font=myfont1)
        self.e3 = Entry(self.window, font=myfont1)
        self.v1 = StringVar()
        self.r1 = Radiobutton(self.window, text="Male", value="Male", variable=self.v1,  font=myfont1)
        self.r2 = Radiobutton(self.window, text="Female", value="Female", variable=self.v1, font=myfont1)

        self.e5 = DateEntry(self.window, borderwidth=2, year=2000, date_pattern='y-mm-dd', background=mycolor3, foreground=mycolor2, font=myfont1)
        self.e6 = Text(self.window, font=myfont1, width=20, height=3)
        #self.v2 = StringVar()
        #self.c1 = Combobox(self.window, values=['Buisnessman', 'Farmers', 'Employee','Labour','GovermentSector','Trader','Doctor','Lawyers','Builders','Artisans','HospitalityBuisness','Transportation','Retailers'], textvariable=self.v2, font=myfont1)
        self.v2 = StringVar()
        self.c1 = Combobox(self.window, textvariable=self.v2, font=myfont1, state='readonly')
        self.c1.bind("<<ComboboxSelected>>", lambda e: self.getAllOccupation())

        self.v3 = StringVar()
        self.c2 = Combobox(self.window, values=['General', 'SC', 'ST', 'OBC', 'ESM'], textvariable=self.v3,font=myfont1)

        self.mytable = Treeview(self.window, columns=['c1', 'c2', 'c3', 'c4', 'c5', 'c6', 'c7','c8'], height=15)
        self.mytable.heading('c1', text="Aadharno")
        self.mytable.heading('c2', text="Name")
        self.mytable.heading('c3', text="Phone")
        self.mytable.heading('c4', text="Gender")
        self.mytable.heading('c5', text="DOB")
        self.mytable.heading('c6', text="Address")
        self.mytable.heading('c7', text="Occupation")
        self.mytable.heading('c8', text="Category")
        self.mytable['show'] = 'headings'
        self.mytable.column('c1', width=80, anchor='center')
        self.mytable.column('c2', width=80, anchor='center')
        self.mytable.column('c3', width=80, anchor='center')
        self.mytable.column('c4', width=80, anchor='center')
        self.mytable.column('c5', width=80, anchor='center')
        self.mytable.column('c6', width=80, anchor='center')
        self.mytable.column('c7', width=80, anchor='center')
        self.mytable.column('c8', width=80, anchor='center')
        self.mytable.bind("<ButtonRelease-1>", lambda e: self.getSelectedRow())

        self.b1 = Button(self.window, text="Save", background=mycolor3, foreground=mycolor2, font=myfont1,command=self.saveData)
        self.b2 = Button(self.window,text="Update", background=mycolor3, foreground=mycolor2, font=myfont1,command=self.updateData)
        self.b3 = Button(self.window,text="Delete",background=mycolor3,foreground=mycolor2,font=myfont1,command=self.deleteData)
        self.b4 = Button(self.window,text="Reset",background=mycolor3,foreground=mycolor2,font=myfont1,command=self.clearpage)
        self.b5 = Button(self.window,text="Fetch",background=mycolor3,foreground=mycolor2,font=myfont1,command=self.fetchData)
        self.b6 = Button(self.window,text="Search",background=mycolor3,foreground=mycolor2,font=myfont1,command=self.searchData)
        self.b7 = Button(self.window,text="Choose",background=mycolor3,foreground=mycolor2,font=myfont1,command=self.chooseImage)
        self.imglbl = Label(self.window,borderwidth=1,relief='groove')

        x1, y1 = 100, 80
        xdiff = 150
        ydiff = 50
        self.hdlbl.place(x=0, y=0, height=70, width=s_w1+250 )


        self.L1.place(x=x1, y=y1)
        self.e1.place(x=x1 + xdiff, y=y1)
        self.b5.place(x=x1+xdiff+xdiff+50, y=y1,width=100,height=25)
        self.mytable.place(x=x1+xdiff+xdiff+160,y=y1)

        y1 += ydiff
        self.L2.place(x=x1, y=y1)
        self.e2.place(x=x1 + xdiff, y=y1)
        self.b6.place(x=x1+xdiff+xdiff+50,y=y1,width=100,height=25)

        y1 += ydiff
        self.L3.place(x=x1, y=y1)
        self.e3.place(x=x1 + xdiff, y=y1)
        y1 += ydiff
        self.L4.place(x=x1, y=y1)
        self.r1.place(x=x1 + xdiff, y=y1)
        self.r2.place(x=x1 + xdiff + xdiff, y=y1)
        y1 += ydiff
        self.L5.place(x=x1, y=y1)
        self.e5.place(x=x1 + xdiff, y=y1)
        y1 += ydiff
        self.L6.place(x=x1, y=y1)
        self.e6.place(x=x1 + xdiff, y=y1)
        y1 += ydiff
        y1 += ydiff
        self.L7.place(x=x1, y=y1)
        self.c1.place(x=x1 + xdiff, y=y1)
        y1 += ydiff
        self.L8.place(x=x1, y=y1)
        self.c2.place(x=x1 + xdiff, y=y1)
        y1 += ydiff
        self.b1.place(x=x1,y=y1,width=150,height=40)
        self.b2.place(x=x1 + xdiff + 50, y=y1, width=150, height=40)
        y1 += ydiff
        self.b3.place(x=x1, y=y1, width=150, height=40)
        self.b4.place(x=x1 + xdiff + 50, y=y1, width=150, height=40)
        self.imgsize = 150
        self.imglbl.place(x=x1 + 450, y=y1 - self.imgsize+50, width=self.imgsize, height=self.imgsize)
        self.b7.place(x=x1 + 450, y=y1+50, width=self.imgsize,height=40 )

        # --------- call required functions --------
        self.databaseConnection()
        self.getAllOccupation()

        self.clearpage()
        self.window.mainloop()
    def chooseImage(self):

        if not os.path.exists("student_images"):
            os.makedirs("student_images")
        filename = askopenfilename(filetypes=[('All Pictures', "*.jpg;*.png;*.jpeg"), ('PNG Images', '*.png'), ('JPG Images', '*.jpg')],parent=self.window)
        print("Filename = ", filename)
        if filename != "":
                #resize and set image on label
            self.simg = Image.open(filename).resize((self.imgsize, self.imgsize))
            self.sphoto = ImageTk.PhotoImage(self.simg)
            self.imglbl.config(image=self.sphoto)
            # create unique name to save
            path = filename.split("/")
            print("path = ",path)
            name = path[-1]
            # print("name = ",name)
            import time
            unique = str(int(time.time()))
            print("unique = ",unique)
            self.actualname = unique + name
            print("actual name = ",self.actualname)

    def databaseConnection(self):
            try:
                self.conn = pymysql.connect(host=myhost, user=myuser, password=mypassword, db=mydb)
                self.curr = self.conn.cursor()
            except Exception as e:
                 messagebox.showerror("Database Error", "Error while connecting with database : \n" + str(e),parent=self.window)

    def saveData(self):
        if self.validationcheck()==False:
             return

        try:
             qry = "insert into register values(%s,%s,%s,%s,%s,%s,%s,%s,%s)"
             rowcount = self.curr.execute(qry, (self.e1.get(), self.e2.get(), self.e3.get(), self.v1.get(),self.e5.get_date(), self.e6.get('0.0', END).strip(), self.v2.get(),self.v3.get(),self.actualname))
             self.conn.commit()
             if rowcount == 1:
                 if self.actualname != self.defaultname:  # new image is selected
                     self.simg.save("student_images//" + self.actualname)
                 messagebox.showinfo("Success", "Data saved successfully", parent=self.window)
                 from occupation import Occupationclass
                 new_window = Toplevel(self.window)
                 Occupationclass(new_window)
                 self.clearpage()
             else:
                  messagebox.showwarning("Failure", "Data not saved successfully", parent=self.window)
        except Exception as e:
             messagebox.showerror("Query Error","Error while executing query : \n"+str(e),parent=self.window)

    def updateData(self):
        if self.validationcheck()==False:
             return
        try:
            qry = "UPDATE register SET name=%s, phoneno=%s, gender=%s, dob=%s, address=%s, occupation=%s,category=%s WHERE aadharno=%s"

            rowcount = self.curr.execute(qry, (self.e2.get(), self.e3.get(), self.v1.get(),
                                       self.e5.get_date(), self.e6.get('0.0', END).strip(), self.v2.get(),self.v3.get(), self.e1.get()))
            self.conn.commit()
            if rowcount == 1:
                 if self.actualname != self.oldname:  # new image is selected
                     self.simg.save("student_images//" + self.actualname)
                     if self.oldname != self.defaultname:  # some image was given in past
                         import os
                         os.remove("student_images//" + self.oldname)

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
                 qry = "delete from register where aadharno=%s"

                 rowcount = self.curr.execute(qry, (self.e1.get()))
                 self.conn.commit()
                 if rowcount == 1:
                     # ------------ delete image from folder --------------
                     if self.oldname != self.defaultname:  # some image was given in past
                         import os
                         os.remove("student_images//" + self.oldname)
                     # -------------------------------------------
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
                Aadharno = self.e1.get()

            else:
                Aadharno = pkcol
            try:
                qry = "SELECT * FROM register WHERE aadharno = %s"

                rowcount = self.curr.execute(qry , (Aadharno,))
                data = self.curr.fetchone()
                print("Fetched Data = " , data)
                self.clearpage()
                if data:
                    self.e1.insert(0,data[0])
                    self.e2.insert(0,data[1])
                    self.e3.insert(0,data[2])
                    self.v1.set(data[3])
                    self.e5.set_date(data[4])
                    self.e6.insert('0.0',data[5])
                    self.v2.set(data[6])
                    self.v3.set(data[7])
                    self.actualname = data[8]
                    self.oldname = data[8]
                    self.simg = Image.open("student_images//" + self.actualname).resize((self.imgsize, self.imgsize))
                    self.sphoto = ImageTk.PhotoImage(self.simg)
                    self.imglbl.config(image=self.sphoto)
                else:
                    messagebox.showwarning("Empty","No Record Found",parent=self.window)
            except Exception as e:
                messagebox.showerror("Query Error","Error while executing query : \n"+str(e),parent=self.window)

            try:
                self.simg = Image.open("student_images//" + self.actualname).resize((self.imgsize, self.imgsize))
                self.sphoto = ImageTk.PhotoImage(self.simg)
                self.imglbl.config(image=self.sphoto)
            except Exception as e:
                messagebox.showwarning("Image Error", f"Could not load image:\n{e}", parent=self.window)
                self.actualname = self.defaultname

    def clearpage(self):
            self.e1.delete(0, END)
            self.e2.delete(0, END)
            self.e3.delete(0, END)
            self.v1.set(None)
            self.e5.delete(0, END)
            self.e6.delete('1.0', END)
            self.c1.set('ChooseOccupation')
            self.c2.set('Choose Category')
            self.actualname = self.defaultname

            self.simg = Image.open("student_images//"+self.defaultname).resize((self.imgsize, self.imgsize))
            self.sphoto = ImageTk.PhotoImage(self.simg)
            self.imglbl.config(image=self.sphoto)
            self.searchData()
    def searchData(self):
            try:
                qry = "select * from register where name like %s"
                rowcount = self.curr.execute(qry, (self.e2.get() + "%"))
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
            if len(self.e1.get())<12:
                messagebox.showwarning("Validation","Enter proper Aadharno.",parent=self.window)
                return False
            elif len(self.e2.get())<1 :
                messagebox.showwarning("Validation","Enter proper Name",parent=self.window)
                return False
            elif len(self.e3.get()) != 10 or not self.e3.get().isdigit():
                messagebox.showwarning("Validation", "Enter proper Phone number\n(10-digits)", parent=self.window)
                return False
            elif not (self.v1.get()=='Male' or self.v1.get()=='Female'):
                messagebox.showwarning("Validation","Select Gender",parent=self.window)
                return False
            elif len(self.e5.get()) <1:
                messagebox.showwarning("Validation","Enter Proper Address",parent=self.window)
                return False
            elif len(self.e6.get('1.0', END).strip()) < 3:
                messagebox.showwarning("Validation", "Enter proper Address", parent=self.window)
                return False
            elif self.v2.get()=='Choose Occupation':
                messagebox.showwarning("Validation","Select Occupation",parent=self.window)
                return False
            elif self.v3.get()=='Choose Category':
                messagebox.showwarning("Validation","Select Category",parent=self.window)
                return False
            return True
    def getAllOccupation(self):
        try:
            qry = "select * from occupationtable "
            rowcount = self.curr.execute(qry)
            data = self.curr.fetchall()
            self.ocplist = []
            if data:
                self.c1_msg = "Choose Occupation"
                for row in data:
                    self.ocplist.append(row[0])
            else:
                self.c1_msg = "No Occupation"
            self.c1.config(values=self.ocplist)
        except Exception as e:
            messagebox.showerror("Query Error", "Error while executing query : \n" + str(e), parent=self.window)



if __name__ == '__main__':
    dummy = Tk()
    Registerclass(dummy)
    dummy.mainloop()




