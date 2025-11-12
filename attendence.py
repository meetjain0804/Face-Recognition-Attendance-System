from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import numpy as np
from time import strftime
from datetime import datetime
import csv
from tkinter import filedialog

mydata =[]
class Attendence:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        #===========VAriables=============
        self.var_atten_id = StringVar()
        self.var_atten_roll = StringVar()
        self.var_atten_name = StringVar()
        self.var_atten_dep = StringVar()
        self.var_atten_time = StringVar()
        self.var_atten_date = StringVar()
        self.var_atten_attendence = StringVar()

        #Image 1
        img1 = Image.open(r"college_images\student_2.jpg")
        img1 = img1.resize((650,200), Image.Resampling.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        label = Label(self.root, image=self.photoimg1)
        label.place(x=0,y=0,width=650,height=200)

        #Image 2
        img2 = Image.open(r"college_images\iStock-182059956_18390_t12.jpg")
        img2 = img2.resize((650,200), Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        label = Label(self.root, image=self.photoimg2)
        label.place(x=650,y=0,width=650,height=200)  

        #title
        title_label=Label(self.root,text="Student Management Attendence System",font=("times new roman",40,"bold"),bg="white",fg="green")
        title_label.place(x=0,y=200,width=1300,height=60)

        #background Image
        img3 = Image.open(r"D:\Face Recognition System\college_images\background.webp")
        img3 = img3.resize((1300, 500), Image.Resampling.LANCZOS)    
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0,y=260,width=1300,height=500)

        #=========Main Frame============
        main_frame = Frame(bg_img,bd=2,bg="white")
        main_frame.place(x=20,y=20,width=1220,height=420)
        
        #=========Left Side Label========== 
        left_frame = LabelFrame(main_frame,text="Student Attendence Details",bd=3,bg="white",relief=RIDGE,font=("times new roman",12,"bold"))
        left_frame.place(x=10,y=10,width=580,height=380)

        #Image
        img4 = Image.open(r"college_images\face-recognition.png")
        img4 = img4.resize((570,100), Image.Resampling.LANCZOS)
        self.photoimg4 = ImageTk.PhotoImage(img4)

        label = Label(left_frame, image=self.photoimg4)
        label.place(x=2,y=0,width=570,height=100) 

        #==Inside left side label==
        left_frame_inside = LabelFrame(left_frame,bd=3,bg="white",relief=RIDGE,font=("times new roman",12,"bold"))
        left_frame_inside.place(x=10,y=110,width=560,height=240)

        #Employee Id label
        attenId_label = Label(left_frame_inside,text="AttendenceId:",font=("times new roman",12,"bold"),bg='white')
        attenId_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)

        attenId_entry = ttk.Entry(left_frame_inside,textvariable=self.var_atten_id,width=17,font=("times new roman",12,"bold"))
        attenId_entry.grid(row=0,column=1,padx=10,pady=5,sticky=W)

        #Roll No label
        roll_no_label = Label(left_frame_inside,text="Roll:",font=("times new roman",12,"bold"),bg='white')
        roll_no_label.grid(row=0,column=2,padx=10,pady=5,sticky=W)

        rollno_entry = ttk.Entry(left_frame_inside,textvariable=self.var_atten_roll,width=17,font=("times new roman",12,"bold"))
        rollno_entry.grid(row=0,column=3,padx=10,pady=5,sticky=W)

        #Employee Name label
        student_name_label = Label(left_frame_inside,text="Name:",font=("times new roman",12,"bold"),bg='white')
        student_name_label.grid(row=1,column=0,padx=10,pady=5,sticky=W)

        student_name_entry = ttk.Entry(left_frame_inside,textvariable=self.var_atten_name,width=17,font=("times new roman",12,"bold"))
        student_name_entry.grid(row=1,column=1,padx=10,pady=5,sticky=W)

        #Department Name label
        dep_label = Label(left_frame_inside,text="Depart:",font=("times new roman",12,"bold"),bg='white')
        dep_label.grid(row=1,column=2,padx=10,pady=5,sticky=W)

        dep_entry = ttk.Entry(left_frame_inside,textvariable=self.var_atten_dep,width=17,font=("times new roman",12,"bold"))
        dep_entry.grid(row=1,column=3,padx=10,pady=5,sticky=W)

        #Time label
        time_label = Label(left_frame_inside,text="Time:",font=("times new roman",12,"bold"),bg='white')
        time_label.grid(row=2,column=0,padx=10,pady=5,sticky=W)

        time_entry = ttk.Entry(left_frame_inside,textvariable=self.var_atten_time,width=17,font=("times new roman",12,"bold"))
        time_entry.grid(row=2,column=1,padx=10,pady=5,sticky=W)

        #date label
        date_label = Label(left_frame_inside,text="Date:",font=("times new roman",12,"bold"),bg='white')
        date_label.grid(row=2,column=2,padx=10,pady=5,sticky=W)

        date_entry = ttk.Entry(left_frame_inside,textvariable=self.var_atten_date,width=17,font=("times new roman",12,"bold"))
        date_entry.grid(row=2,column=3,padx=10,pady=5,sticky=W)

        #Attendance Status
        attendance_label = Label(left_frame_inside,text="Attendence Status:",font=("times new roman",12,"bold"),bg='white')
        attendance_label.grid(row=3,column=0,padx=10,pady=5,sticky=W)

        atten_comb0 = ttk.Combobox(left_frame_inside,textvariable=self.var_atten_attendence,font=("times new roman",12,"bold"),state='readonly',width=15)
        atten_comb0["values"] = ("Status","Present","Absent")
        atten_comb0.current(0)
        atten_comb0.grid(row=3,column=1,padx=10,pady=5,sticky=W)

        #button frame
        btm_frame = Frame(left_frame_inside,bd=2,relief=RIDGE,bg="white")
        btm_frame.place(x=5,y=170,width=545,height=35)

        import_btn = Button(btm_frame,text="Import csv",command=self.importCsv,width=15,font=("times new roman",12,"bold"),bg="green",fg="white")
        import_btn.grid(row=0,column=0)

        export_btn = Button(btm_frame,text="Export csv",command=self.exportCsv,width=15,font=("times new roman",12,"bold"),bg="green",fg="white")
        export_btn.grid(row=0,column=1)

        update_btn = Button(btm_frame,text="Update",width=15,font=("times new roman",12,"bold"),bg="green",fg="white")
        update_btn.grid(row=0,column=2)

        reset_btn = Button(btm_frame,command=self.reset_data,text="Reset",width=15,font=("times new roman",12,"bold"),bg="green",fg="white")
        reset_btn.grid(row=0,column=3)
         

        #=======Right Side Label==========
        reight_frame = LabelFrame(main_frame,text="Attendence Details",bd=3,bg="white",relief=RIDGE,font=("times new roman",12,"bold"))
        reight_frame.place(x=600,y=10,width=610,height=380)

        #table frame
        tabel_frame = LabelFrame(reight_frame,bd=3,bg="white",relief=RIDGE,font=("times new roman",12,"bold"))
        tabel_frame.place(x=5,y=5,width=590,height=345)

        scroll_x = ttk.Scrollbar(tabel_frame,orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(tabel_frame,orient=VERTICAL)

        self.AttendenceRoprtTable = ttk.Treeview(tabel_frame,column=("id","roll","name","department","time","date","attendence"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.AttendenceRoprtTable.xview)
        scroll_y.config(command=self.AttendenceRoprtTable.yview)

        self.AttendenceRoprtTable.heading("id",text="Attendence Id")
        self.AttendenceRoprtTable.heading("roll",text="Roll")
        self.AttendenceRoprtTable.heading("name",text="Name")
        self.AttendenceRoprtTable.heading("department",text="Department")
        self.AttendenceRoprtTable.heading("time",text="Time")
        self.AttendenceRoprtTable.heading("date",text="Date")
        self.AttendenceRoprtTable.heading("attendence",text="Attendence")
        self.AttendenceRoprtTable["show"] = "headings"

        self.AttendenceRoprtTable.column("id",width=100)
        self.AttendenceRoprtTable.column("roll",width=100)
        self.AttendenceRoprtTable.column("name",width=100)
        self.AttendenceRoprtTable.column("department",width=100)
        self.AttendenceRoprtTable.column("time",width=100)
        self.AttendenceRoprtTable.column("date",width=100)
        self.AttendenceRoprtTable.column("attendence",width=100)

        self.AttendenceRoprtTable.pack(fill=BOTH,expand=1)

        self.AttendenceRoprtTable.bind("<ButtonRelease>",self.get_cursor)

    
    #==========Fetch Data=================
    def fetch_data(self,rows):
        self.AttendenceRoprtTable.delete(*self.AttendenceRoprtTable.get_children())
        for i in rows:
            self.AttendenceRoprtTable.insert("",END,values=i)
    
    #=========Import csv=================
    def importCsv(self):
        global mydata
        mydata.clear()
        fln = filedialog.askopenfilename(initialdir = os.getcwd(),title="Open CSV",filetypes=(("CSV File","*.csv"),("All File","*.*")),parent=self.root)

        if not fln:
            return
    
        with open(fln) as myfile:
            csvread = csv.reader(myfile,delimiter=",")
            for i in csvread:
                mydata.append(i)
            self.fetch_data(mydata)

    #============Export csv=============
    def exportCsv(self):
        try:
            if len(mydata) < 1:
                messagebox.showerror("No Data","No Data Found",parent=self.root)
                return False
            fln = filedialog.asksaveasfilename(initialdir = os.getcwd(),title="Open CSV",filetypes=(("CSV File","*.csv"),("All File","*.*")),parent=self.root)
            with open(fln,mode="w",newline="") as myfile:
                exp_write = csv.writer(myfile,delimiter=",")
                for i in mydata:
                    exp_write.writerow(i)
                messagebox.showinfo("Data Export","Your data exported to" + os.path.basename(fln) + "successfully")
        except Exception as es:
                messagebox.showerror("Error",f"Due To :{str(es)}",parent=self.root) 

    
    def get_cursor(self,event=""):
        cursor_row = self.AttendenceRoprtTable.focus()
        content = self.AttendenceRoprtTable.item(cursor_row)
        rows = content['values']
        self.var_atten_id.set(rows[0])
        self.var_atten_roll.set(rows[1])
        self.var_atten_name.set(rows[2])
        self.var_atten_dep.set(rows[3])
        self.var_atten_time.set(rows[4])
        self.var_atten_date.set(rows[5])
        self.var_atten_attendence.set(rows[6])

    def reset_data(self):
        self.var_atten_id.set("")
        self.var_atten_roll.set("")
        self.var_atten_name.set("")
        self.var_atten_dep.set("")
        self.var_atten_time.set("")
        self.var_atten_date.set("")
        self.var_atten_attendence.set("")

    
           


    

if __name__ == "__main__":
    root=Tk()
    obj = Attendence(root) 
    root.mainloop()