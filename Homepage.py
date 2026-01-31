from tkinter import *
from tkinter import messagebox

from ChangePassword import ChangePasswordClass
from clients import Userclass
from details import *
from PIL import Image, ImageTk

from loan import loanclass
from regestrationpage import Registerclass
from occupation import Occupationclass
from recordbycategory import Record3Class
from recordbyoccupation import Record2Class
from recordbydob import Record1Class
from membershiprecord import  Record4Class
from investrecord import Record5Class
from loanrecord import Record6Class

class HomeClass:
    def __init__(self,un,ut):
        self.utype = ut
        self.uname = un
        self.window = Tk()
        self.window.wm_title("Home Page")
        w=self.window.winfo_screenwidth()
        h=self.window.winfo_screenheight()
        s_w1=w//2
        s_h1=h//2
        s_x1=w//4
        s_y1=h//4
        self.window.minsize(s_w1,s_h1)
        #self.window.maxsize(s_w1,s_h1)
        self.window.geometry("%dx%d+%d+%d" % (s_w1,s_h1,s_x1,s_y1))
        self.window.state('zoomed')
        mycolor1 = '#3DD6C7'
        mycolor2 = '#E8EFEC'
        myfont1= ('Times New Roman',14)
        self.hdlb = Label(self.window, text=app_name,background="#C0DCEC",font=("Times New Roman",50))
        self.f1=Frame(self.window,background="#45B08C")
        self.imglbl = Label(self.window,background="#48BCD1")
        hd_height=70
        frame_width=200
        self.hdlb.place(x=0,y=0,width=w,height=hd_height)
        self.f1.place(x=0,y=hd_height,width=frame_width,height=h-hd_height)
        self.imglbl.place(x=frame_width,y=hd_height,width=w-frame_width,height=h-hd_height)

##15998E
        b_w=frame_width-4
        b_h=40



        self.b1 = Button(self.f1, text="Registration", background=mycolor1, font=myfont1,foreground=mycolor2,command=lambda :Registerclass(self.window))
        self.b1_img = ImageTk.PhotoImage(Image.open("app_images/digital-identity.png").resize((20, 20)))
        self.b1.configure(image=self.b1_img, compound=TOP)

        self.b2 = Button(self.f1, text='Occupation', background=mycolor1, font=myfont1, foreground=mycolor2,image=self.b1_img, compound=TOP,command=lambda :Occupationclass(self.window))
        self.b3 = Button(self.f1, text='User', background=mycolor1, font=myfont1, foreground=mycolor2,image=self.b1_img, compound=TOP,command=lambda :Userclass(self.window))


        self.b4 = Button(self.f1, text='Record By Category', background=mycolor1, font=myfont1, foreground=mycolor2,image=self.b1_img, compound=LEFT,command=lambda :Record3Class(self.window))

        self.b5 = Button(self.f1, text='Record By \nOccupation', background=mycolor1, font=myfont1, foreground=mycolor2,image=self.b1_img, compound=LEFT,command=lambda :Record2Class(self.window))

        self.b6 = Button(self.f1, text='Record By DOB', background=mycolor1, font=myfont1, foreground=mycolor2,image=self.b1_img, compound=TOP,command=lambda :Record1Class(self.window))

        self.b7 = Button(self.f1, text='Change Password', background=mycolor1, font=myfont1, foreground=mycolor2,image=self.b1_img, compound=TOP,command=lambda : ChangePasswordClass(self.window,self.uname) )
        self.b8 = Button(self.f1,text='Loan Details',background=mycolor1,font=myfont1,foreground=mycolor2,image=self.b1_img,compound=TOP,command=lambda :loanclass(self.window))
        self.b9= Button(self.f1, text='Membership Record', background=mycolor1, font=myfont1, foreground=mycolor2,image=self.b1_img, compound=TOP, command=lambda: Record4Class(self.window))
        self.b10 = Button(self.f1, text='Investment Record', background=mycolor1, font=myfont1, foreground=mycolor2,image=self.b1_img, compound=TOP, command=lambda: Record5Class(self.window))
        self.b11= Button(self.f1, text='Loan Record', background=mycolor1, font=myfont1, foreground=mycolor2,image=self.b1_img, compound=TOP, command=lambda: Record6Class(self.window))
        self.b12 = Button(self.f1, text='Logout', background=mycolor1, font=myfont1, foreground=mycolor2,image=self.b1_img, compound=TOP, command=self.quitter)
        x1 = 1
        y1 = 0
        y_diff = b_h + 5
        self.b1.place(x=x1, y=y1, width=b_w, height=b_h)
        y1 += y_diff

        self.b2.place(x=x1, y=y1, width=b_w, height=b_h)
        y1 += y_diff
        self.b3.place(x=x1, y=y1, width=b_w, height=b_h)
        y1 += y_diff

        self.b4.place(x=x1, y=y1, width=b_w, height=b_h)
        y1 += y_diff
        self.b5.place(x=x1, y=y1, width=b_w, height=b_h)
        y1 += y_diff
        self.b6.place(x=x1, y=y1, width=b_w, height=b_h)
        y1 += y_diff
        self.b7.place(x=x1, y=y1, width=b_w, height=b_h)
        y1 += y_diff

        self.b8.place(x=x1, y=y1, width=b_w, height=b_h)
        y1 += y_diff
        self.b9.place(x=x1, y=y1, width=b_w, height=b_h)
        y1+=y_diff

        self.b10.place(x=x1, y=y1, width=b_w, height=b_h)
        y1+=y_diff
        self.b11.place(x=x1, y=y1, width=b_w, height=b_h)
        y1+=y_diff
        self.b12.place(x=x1, y=y1, width=b_w, height=b_h)
        self.bg_img = Image.open("app_images/bg.png").resize((w - frame_width, h - hd_height))
        self.bg_photo = ImageTk.PhotoImage(self.bg_img)
        self.imglbl.config(image=self.bg_photo)

        self.window.mainloop()


    def quitter(self):
        ans = messagebox.askquestion("Confirmation", "Are you sure to Logout ? ", parent=self.window)
        if ans == "yes":
            self.window.destroy()
            from login import LoginTextclass
            LoginTextclass()


if __name__ == '__main__':
    obj=HomeClass("abc","Admin")
    obj.window.mainloop()