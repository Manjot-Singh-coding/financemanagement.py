from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from tkinter.filedialog import askopenfilename
import os
import pymysql
from tkinter.ttk import Combobox , Treeview
from tkcalendar import DateEntry
from PIL import Image, ImageTk
import face_recognition
from details import *
class Userclass:
    defaultname = "img.png"  # make sure this file exists in student_images/
    def __init__(self,pwindow):
        self.window=Toplevel(pwindow)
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
        self.hdlbl = Label(self.window, text="User Page",background=mycolor1, foreground=mycolor4,
                           font=('Cambria', 30, 'bold'), borderwidth=5)
        self.L1 = Label(self.window, text='Username', background=mycolor3, foreground=mycolor2, font=myfont1)
        self.L2 = Label(self.window, text='Password', background=mycolor3, foreground=mycolor2, font=myfont1)
        self.L3 = Label(self.window,text='Usertype', background=mycolor3, foreground=mycolor2, font=myfont1)
        self.L4 = Label(self.window,text='Picture', background=mycolor3, foreground=mycolor2, font=myfont1)




        self.e1 = Entry(self.window, font=myfont1)
        self.e2 = Entry(self.window, font=myfont1,show='*')

        self.v1 = StringVar()
        self.c1 = Combobox(self.window, values=['Admin', 'Employee','Manager','User','CEO'], textvariable=self.v1, font=myfont1,state='readonly')

        self.mytable = Treeview(self.window, columns=['c1', 'c2'], height=15)
        self.mytable.heading('c1', text="Username")
        self.mytable.heading('c2', text="Usertype")

        self.mytable['show'] = 'headings'
        self.mytable.column('c1', width=300, anchor='center')
        self.mytable.column('c2', width=300, anchor='center')

        self.mytable.bind("<ButtonRelease-1>", lambda e: self.getSelectedRow())

        self.b1 = Button(self.window, text="Save", background=mycolor3, foreground=mycolor2, font=myfont1,command=self.saveData)
        self.b2 = Button(self.window,text="Update", background=mycolor3, foreground=mycolor2, font=myfont1,command=self.updateData)
        self.b3 = Button(self.window,text="Delete",background=mycolor3,foreground=mycolor2,font=myfont1,command=self.deleteData)
        self.b4 = Button(self.window,text="Reset",background=mycolor3,foreground=mycolor2,font=myfont1,command=self.clearpage)
        self.b5 = Button(self.window,text="Fetch",background=mycolor3,foreground=mycolor2,font=myfont1,command=self.fetchData)
        self.b6 = Button(self.window,text="Search",background=mycolor3,foreground=mycolor2,font=myfont1,command=self.searchData)
        self.b7 = Button(self.window,text="Choose",background=mycolor3,foreground=mycolor2,font=myfont1,command=self.chooseImage)
        self.b8 = Button(self.window, text="Capture", background=mycolor3, foreground=mycolor1, font=myfont1,command=self.openCapturePic)
        self.imglbl = Label(self.window,borderwidth=1,relief='groove')
        x1, y1 = 10, 80
        xdiff = 150
        ydiff = 50

        self.hdlbl.place(x=0, y=0, height=70, width=s_w1+250)

        self.L1.place(x=x1, y=y1)
        self.e1.place(x=x1 + xdiff, y=y1)
        self.b5.place(x=x1 + xdiff + xdiff + 50, y=y1, width=100, height=25)
        self.mytable.place(x=x1 + xdiff + xdiff + 160, y=y1)
        y1 += ydiff
        self.L2.place(x=x1, y=y1)
        self.e2.place(x=x1 + xdiff, y=y1)
        self.b6.place(x=x1 + xdiff + xdiff + 50, y=y1, width=100, height=25)
        y1 += ydiff
        self.L3.place(x=x1, y=y1)
        self.c1.place(x=x1 + xdiff, y=y1)
        y1 += ydiff
        self.L4.place(x=x1, y=y1)
        self.imgsize = 150
        self.imglbl.place(x=x1 + xdiff, y=y1, width=self.imgsize, height=self.imgsize)
        self.b7.place(x=x1 + xdiff, y=y1 + self.imgsize, width=self.imgsize, height=40)

        y1 += self.imgsize
        y1 += ydiff
        self.b8.place(x=x1 + xdiff, y=y1, width=self.imgsize, height=40)
        y1 += ydiff
        self.b1.place(x=x1, y=y1, width=150, height=40)
        self.b2.place(x=x1 + xdiff + 50, y=y1, width=150, height=40)
        y1 += ydiff
        self.b3.place(x=x1, y=y1, width=150, height=40)
        self.b4.place(x=x1 + xdiff + 50, y=y1, width=150, height=40)

        # --------- call required functions --------
        self.databaseConnection()
        self.window.bind("<FocusIn>", lambda e: self.show_capture_img())
        self.flag = False
        self.clearpage()
        self.window.mainloop()


    def show_capture_img(self):
        if self.flag == True:
            self.flag = False
            #show image on label
            filename = "clients_images/captured_photo.jpg"


            # resize and set image on label
            self.simg = Image.open(filename).resize((self.imgsize, self.imgsize))
            self.simg.save("captured_photo.jpg")
            self.flag = True  # let `show_capture_img` load and validate it
            #self.show_capture_img()

            self.sphoto = ImageTk.PhotoImage(self.simg)
            self.imglbl.config(image=self.sphoto)

            # create unique name to save
            path = filename.split("/")
            # print("path = ",path)
            name = path[-1]
            # print("name = ",name)
            import time
            unique = str(int(time.time()))
            # print("unique = ",unique)
            self.actualname = unique + name
            # print("actual name = ",self.actualname)

            # ------- check face in image -----------
            image = face_recognition.load_image_file(filename)
            face_locations = face_recognition.face_locations(image)
            if len(face_locations) != 1:
                messagebox.showwarning("Input Error", "Please Select One Face Image ", parent=self.window)
                self.actualname = self.defaultname

                self.simg = Image.open("clients_images//" + self.actualname).resize((self.imgsize, self.imgsize))
                self.sphoto = ImageTk.PhotoImage(self.simg)
                self.imglbl.config(image=self.sphoto)

    def openCapturePic(self):
        self.flag=True
        from CapturePic import CaptureClass
        CaptureClass(self.window)
    def chooseImage(self):

        if not os.path.exists("app_images/student_images"):
            os.makedirs("app_images/student_images")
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

            image = face_recognition.load_image_file(filename)
            face_locations = face_recognition.face_locations(image)
            if len (face_locations) != 1:
                messagebox.showwarning("Input Error", "Please Select One Face Image", parent=self.window)
                self.actualname = self.defaultname
                self.simg = Image.open("clients_images//" + self.actualname).resize((self.imgsize, self.imgsize))
                self.sphoto = ImageTk.PhotoImage(self.simg)
                self.imglbl.config(image=self.sphoto)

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
             qry = "insert into user values(%s,%s,%s,%s)"
             rowcount = self.curr.execute(qry, (self.e1.get(),self.v1.get(),self.e2.get(),self.actualname))
             self.conn.commit()
             if rowcount == 1:
                 if self.actualname != self.defaultname:  # new image is selected
                     self.simg.save("clients_images//" + self.actualname)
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
            qry = "UPDATE user SET password=%s, usertype=%s,pic=%s WHERE username=%s"

            rowcount = self.curr.execute(qry, (self.e2.get(), self.v1.get(),self.actualname, self.e1.get()))

            self.conn.commit()
            if rowcount == 1:
                 if self.actualname != self.oldname:  # new image is selected
                     self.simg.save("clients_images//" + self.actualname)
                     if self.oldname != self.defaultname:  # some image was given in past
                         import os
                         os.remove("clients_images" + self.oldname)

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
                 qry = "delete from user where username=%s"

                 rowcount = self.curr.execute(qry, (self.e1.get(),))
                 self.conn.commit()
                 if rowcount == 1:
                     # ------------ delete image from folder --------------
                     if self.oldname != self.defaultname:  # some image was given in past
                         import os
                         os.remove("clients_images//" + self.oldname)
                     # -------------------------------------------
                     messagebox.showinfo("Success", "Data Deleted successfully", parent=self.window)
                     self.clearpage()
                 else:
                     messagebox.showwarning("Failure", "Data not deleted successfully", parent=self.window)
             except Exception as e:
                 messagebox.showerror("Query Error", "Error while executing query : \n" + str(e),parent=self.window)
    def getSelectedRow(self):
         id = self.mytable.focus()
         #print("Id = ",id)
         rowdata = self.mytable.item(id)
         #print("Row Data = ",rowdata)
         rowvalues = rowdata['values']
         #print("Row Values = ",rowvalues)
         col1 = rowvalues[0]
         #print("Column 1 = ",col1)
         self.fetchData(col1)
    def fetchData(self,pkcol=None):
        if pkcol==None:
            username = self.e1.get()

        else:
            username = pkcol
        try:
                qry = "SELECT * FROM user WHERE username = %s"

                rowcount = self.curr.execute(qry , (username,))
                data = self.curr.fetchone()
                #print("Fetched Data = " , data)
                self.clearpage()
                if data:
                    self.e1.insert(0,data[0])
                    self.e2.insert(0,data[2])

                    self.v1.set(data[1])
                    self.actualname = data[3]
                    self.oldname = data[3]
                    self.simg = Image.open("clients_images//" + self.actualname).resize((self.imgsize, self.imgsize))
                    self.sphoto = ImageTk.PhotoImage(self.simg)
                    self.imglbl.config(image=self.sphoto)
                else:
                    messagebox.showwarning("Empty","No Record Found",parent=self.window)
        except Exception as e:
                messagebox.showerror("Query Error","Error while executing query : \n"+str(e),parent=self.window)



    def clearpage(self):
            self.e1.delete(0, END)
            self.e2.delete(0, END)
            self.c1.set("Choose Usertype")
            if not os.path.exists("clients_images"):
                os.makedirs("clients_images")

            self.actualname = self.defaultname
            self.simg = Image.open("clients_images//" + self.defaultname).resize((self.imgsize, self.imgsize))
            self.sphoto = ImageTk.PhotoImage(self.simg)
            self.imglbl.config(image=self.sphoto)
            self.searchData()
    def searchData(self):
            try:
                usertype = self.v1.get()
                if usertype=="Choose Usertype":
                    usertype=""
                qry = "select * from user where usertype like %s"
                rowcount = self.curr.execute(qry, (usertype + "%"),)
                data = self.curr.fetchall()
                # print(data)
                self.mytable.delete(*self.mytable.get_children())  # clear rows of table
                if data:
                    for row in data:
                        myrow = [row[0],row[1]]
                        self.mytable.insert("",END, values=myrow)
                else:
                    messagebox.showwarning("Empty", "No Record Found", parent=self.window)
            except Exception as e:
                messagebox.showerror("Query Error", "Error while executing query : \n" + str(e), parent=self.window)
    def validationcheck(self):
            if len(self.e1.get())<1:
                messagebox.showwarning("Validation","Enter proper Username",parent=self.window)
                return False
            elif not self.e2.get().isdigit() :
                messagebox.showwarning("Validation","Enter proper Password",parent=self.window)
                return False

            elif self.v1.get()=='Choose UserType':
                messagebox.showwarning("Validation","Select The Type of the user",parent=self.window)
                return False
            return True


if __name__ == '__main__':
    dummy = Tk()
    Userclass(dummy)
    dummy.mainloop()



