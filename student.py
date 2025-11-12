from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os


class Student:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")



        #================Variables=================
        self.var_dep = StringVar()
        self.var_course = StringVar()
        self.var_year = StringVar()
        self.var_semester = StringVar()
        self.var_std_id = StringVar()
        self.var_std_name = StringVar()
        self.var_div = StringVar()
        self.var_roll = StringVar()
        self.var_gender = StringVar()
        self.var_dob = StringVar()
        self.var_email = StringVar()
        self.var_phone = StringVar()
        self.var_address = StringVar()
        self.var_teacher = StringVar()
        
        
        #first Image
        img = Image.open(r"college_images\student_1.jpg")
        #Resampling is use for high level to convert in low level image
        img = img.resize((400, 100), Image.Resampling.LANCZOS)    
        self.photoimg = ImageTk.PhotoImage(img)

        label = Label(self.root, image=self.photoimg)
        label.place(x=0,y=0,width=400,height=100)

        #second Image
        img1 = Image.open(r"college_images\Students.jpg")
        img1 = img1.resize((500, 100), Image.Resampling.LANCZOS)    
        self.photoimg1 = ImageTk.PhotoImage(img1)

        label = Label(self.root, image=self.photoimg1)
        label.place(x=400,y=0,width=500,height=100)

        #Third Image
        img2 = Image.open(r"college_images\student_2.jpg")
        img2 = img2.resize((400, 100), Image.Resampling.LANCZOS)    
        self.photoimg2 = ImageTk.PhotoImage(img2)

        label = Label(self.root, image=self.photoimg2)
        label.place(x=900,y=0,width=400,height=100)

        #background Image
        img3 = Image.open(r"college_images\background.webp")
        img3 = img3.resize((1300, 710), Image.Resampling.LANCZOS)    
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0,y=100,width=1300,height=710)

        #title        
        title_label=Label(bg_img,text="STUDENT  MANAGMENT  SYSTEM",font=("times new roman",25,"bold"),bg="white",fg="green")
        title_label.place(x=0,y=0,width=1300,height=35)

        #Main Frame
        main_frame = Frame(bg_img,bd=2,bg="white")
        main_frame.place(x=20,y=50,width=1230,height=550)
        
        #=========Left Side Label========== 
        left_frame = LabelFrame(main_frame,bd=3,bg="white",relief=RIDGE,text="STUDENT  DETAILS",font=("times new roman",12,"bold"))
        left_frame.place(x=10,y=10,width=650,height=530)


        #current course label
        current_course_frame = LabelFrame(left_frame,bd=2,bg="white",relief=RIDGE,text="Current Course Information",font=("times new roman",12,"bold"))
        current_course_frame.place(x=5,y=10,width=630,height=130)

        #Department
        dep_label = Label(current_course_frame,text="Department:-",font=("times new roman",12,"bold"),bg='white')
        dep_label.grid(row=0,column=0,padx=10,sticky=W)

        dep_comb0 = ttk.Combobox(current_course_frame,textvariable=self.var_dep,font=("times new roman",12,"bold"),state='readonly',width=20)
        dep_comb0["values"] = ("Select Department","CE","IT","Civil","Mechanical")
        dep_comb0.current(0)
        dep_comb0.grid(row=0,column=1,padx=2,pady=10,sticky=W)

        #Course
        course_label = Label(current_course_frame,text="Course:-",font=("times new roman",12,"bold"),bg='white')
        course_label.grid(row=0,column=2,padx=10,sticky=W)

        course_comb0 = ttk.Combobox(current_course_frame,textvariable=self.var_course,font=("times new roman",12,"bold"),state='readonly',width=20)
        course_comb0["values"] = ("Select Course","BE","BTEch")
        course_comb0.current(0)
        course_comb0.grid(row=0,column=3,padx=2,pady=10,sticky=W)

        #Year
        year_label = Label(current_course_frame,text="Year:-",font=("times new roman",12,"bold"),bg='white')
        year_label.grid(row=1,column=0,padx=10,sticky=W)

        year_comb0 = ttk.Combobox(current_course_frame,textvariable=self.var_year,font=("times new roman",12,"bold"),state='readonly',width=20)
        year_comb0["values"] = ("Select Year","1st","2nd","3rd","4th")
        year_comb0.current(0)
        year_comb0.grid(row=1,column=1,padx=2,pady=10,sticky=W)

        #Semester
        sem_label = Label(current_course_frame,text="Year:-",font=("times new roman",12,"bold"),bg='white')
        sem_label.grid(row=1,column=2,padx=10,sticky=W)

        sem_comb0 = ttk.Combobox(current_course_frame,textvariable=self.var_semester,font=("times new roman",12,"bold"),state='readonly',width=20)
        sem_comb0["values"] = ("Select Semester","1","2","3","4","5","6","7","8")
        sem_comb0.current(0)
        sem_comb0.grid(row=1,column=3,padx=2,pady=10,sticky=W)

        #Class Student label
        class_student_frame = LabelFrame(left_frame,text="Class Student Information",font=("times new roman",12,"bold"),bd=2,bg="white",relief=RIDGE)
        class_student_frame.place(x=5,y=150,width=630,height=340)

        #Student Id label
        studentId_label = Label(class_student_frame,text="Student Id:",font=("times new roman",12,"bold"),bg='white')
        studentId_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)

        student_entry = ttk.Entry(class_student_frame,textvariable=self.var_std_id,width=20,font=("times new roman",12,"bold"))
        student_entry.grid(row=0,column=1,padx=10,pady=5,sticky=W)

        #Student Name label
        student_name_label = Label(class_student_frame,text="Student Name:",font=("times new roman",12,"bold"),bg='white')
        student_name_label.grid(row=0,column=2,padx=10,pady=5,sticky=W)

        student_name_entry = ttk.Entry(class_student_frame,textvariable=self.var_std_name,width=20,font=("times new roman",12,"bold"))
        student_name_entry.grid(row=0,column=3,padx=10,pady=5,sticky=W)

        #Class Devision label
        division_label = Label(class_student_frame,text="Class Division:",font=("times new roman",12,"bold"),bg='white')
        division_label.grid(row=1,column=0,padx=10,pady=5,sticky=W)  

        division_comb0 = ttk.Combobox(class_student_frame,textvariable=self.var_div,font=("times new roman",12,"bold"),state='readonly',width=18)
        division_comb0["values"] = ("A","B","C","D","E")
        division_comb0.current(0)
        division_comb0.grid(row=1,column=1,padx=10,pady=5,sticky=W)

        #Roll No label
        rollno_label = Label(class_student_frame,text="Roll No:",font=("times new roman",12,"bold"),bg='white')
        rollno_label.grid(row=1,column=2,padx=10,pady=5,sticky=W)

        rollno_entry = ttk.Entry(class_student_frame,textvariable=self.var_roll,width=20,font=("times new roman",12,"bold"))
        rollno_entry.grid(row=1,column=3,padx=10,pady=5,sticky=W)

        #Gender label
        gender_label = Label(class_student_frame,text="Gender:",font=("times new roman",12,"bold"),bg='white')
        gender_label.grid(row=3,column=0,padx=10,pady=5,sticky=W)

        gender_comb0 = ttk.Combobox(class_student_frame,textvariable=self.var_gender,font=("times new roman",12,"bold"),state='readonly',width=18)
        gender_comb0["values"] = ("Male","Female","Other")
        gender_comb0.current(0)
        gender_comb0.grid(row=3,column=1,padx=10,pady=5,sticky=W)

        #DOB label
        dob_label = Label(class_student_frame,text="Date Of Birth:",font=("times new roman",12,"bold"),bg='white')
        dob_label.grid(row=3,column=2,padx=10,pady=5,sticky=W)

        dob_entry = ttk.Entry(class_student_frame,textvariable=self.var_dob,width=20,font=("times new roman",12,"bold"))
        dob_entry.grid(row=3,column=3,padx=10,pady=5,sticky=W)

        #Email label
        email_label = Label(class_student_frame,text="Email:",font=("times new roman",12,"bold"),bg='white')
        email_label.grid(row=4,column=0,padx=10,pady=5,sticky=W)

        email_entry = ttk.Entry(class_student_frame,textvariable=self.var_email,width=20,font=("times new roman",12,"bold"))
        email_entry.grid(row=4,column=1,padx=10,pady=5,sticky=W)

        #Phone no label
        phoneno_label = Label(class_student_frame,text="Phone No:",font=("times new roman",12,"bold"),bg='white')
        phoneno_label.grid(row=4,column=2,padx=10,pady=5,sticky=W)

        phoneno_entry = ttk.Entry(class_student_frame,textvariable=self.var_phone,width=20,font=("times new roman",12,"bold"))
        phoneno_entry.grid(row=4,column=3,padx=10,pady=5,sticky=W)

        #Address label
        address_label = Label(class_student_frame,text="Address:",font=("times new roman",12,"bold"),bg='white')
        address_label.grid(row=5,column=0,padx=10,pady=5,sticky=W)

        address_entry = ttk.Entry(class_student_frame,textvariable=self.var_address,width=20,font=("times new roman",12,"bold"))
        address_entry.grid(row=5,column=1,padx=10,pady=5,sticky=W)

        #teacher Name label
        teacher_label = Label(class_student_frame,text="Teacher Name:",font=("times new roman",12,"bold"),bg='white')
        teacher_label.grid(row=5,column=2,padx=10,pady=5,sticky=W)

        teacher_entry = ttk.Entry(class_student_frame,textvariable=self.var_teacher,width=20,font=("times new roman",12,"bold"))
        teacher_entry.grid(row=5,column=3,padx=10,pady=5,sticky=W)

        #radio button
        self.var_radio1 = StringVar()
        radiobtn1 = ttk.Radiobutton(class_student_frame,variable=self.var_radio1,text="Take Photo Sample",value="Yes")
        radiobtn1.grid(row=6,column=0)

        radiobtn2 = ttk.Radiobutton(class_student_frame,variable=self.var_radio1,text="No Photo Sample",value="No")
        radiobtn2.grid(row=6,column=1)

        #button frame
        btm_frame = Frame(class_student_frame,bd=2,relief=RIDGE,bg="white")
        btm_frame.place(x=5,y=220,width=610,height=35)

        save_btn = Button(btm_frame,command=self.add_data,text="Save",width=16,font=("times new roman",12,"bold"),bg="green",fg="white")
        save_btn.grid(row=0,column=0)

        update_btn = Button(btm_frame,command=self.update_data,text="Update",width=16,font=("times new roman",12,"bold"),bg="green",fg="white")
        update_btn.grid(row=0,column=1)

        delete_btn = Button(btm_frame,command=self.delete_data,text="Delete",width=16,font=("times new roman",12,"bold"),bg="green",fg="white")
        delete_btn.grid(row=0,column=2)

        reset_btn = Button(btm_frame,command=self.reset_data,text="Reset",width=16,font=("times new roman",12,"bold"),bg="green",fg="white")
        reset_btn.grid(row=0,column=3)

        btm_frame1 = Frame(class_student_frame,bd=2,relief=RIDGE,bg="white")
        btm_frame1.place(x=5,y=270,width=610,height=35)

        take_photo_btn = Button(btm_frame1,command=self.generate_dataset,text="Take Photo Sample",width=33,font=("times new roman",12,"bold"),bg="green",fg="white")
        take_photo_btn.grid(row=0,column=0)

        update_photo_btn = Button(btm_frame1,text="Update Photo Sample",width=33,font=("times new roman",12,"bold"),bg="green",fg="white")
        update_photo_btn.grid(row=0,column=1)




        #=======Right Side Label==========
        reight_frame = LabelFrame(main_frame,bd=3,bg="white",relief=RIDGE,text="STUDENT  DETAILS",font=("times new roman",12,"bold"))
        reight_frame.place(x=670,y=10,width=550,height=530)

        #search Frame
        search_frame = LabelFrame(reight_frame,bd=2,bg="white",relief=RIDGE,text="Search System",font=("times new roman",12,"bold"))
        search_frame.place(x=5,y=10,width=530,height=70)

        search_label = Label(search_frame,text="Search By",font=("times new roman",12,"bold"),bg='green',fg="white")
        search_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)

        search_comb0 = ttk.Combobox(search_frame,font=("times new roman",12,"bold"),state='readonly',width=10)
        search_comb0["values"] = ("Select","Roll_No","Name","Phone_No")
        search_comb0.current(0)
        search_comb0.grid(row=0,column=1,padx=2,pady=10,sticky=W)

        search_entry = ttk.Entry(search_frame,width=15,font=("times new roman",12,"bold"))
        search_entry.grid(row=0,column=2,padx=10,pady=5,sticky=W)

        search_btn = Button(search_frame,text="Search",width=8,font=("times new roman",10,"bold"),bg="green",fg="white")
        search_btn.grid(row=0,column=3,padx=2)

        showall_btn = Button(search_frame,text="Show All",width=8,font=("times new roman",10,"bold"),bg="green",fg="white")
        showall_btn.grid(row=0,column=4,padx=2)


        #========Tabel Frame========
        tabel_frame = Frame(reight_frame,bd=2,bg="white",relief=RIDGE)
        tabel_frame.place(x=5,y=100,width=530,height=400)

        scroll_x = ttk.Scrollbar(tabel_frame,orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(tabel_frame,orient=VERTICAL)

        self.student_table = ttk.Treeview(tabel_frame,column=("dep","course","year","sem","id","name","div","rollno","gender","dob","email","phone","address","teacher","photo"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)


        self.student_table.heading("dep",text="Department")
        self.student_table.heading("course",text="Course")
        self.student_table.heading("year",text="Year")
        self.student_table.heading("sem",text="Semester")
        self.student_table.heading("id",text="StudentId")
        self.student_table.heading("name",text="Name")
        self.student_table.heading("div",text="Division")
        self.student_table.heading("rollno",text="Roll No")
        self.student_table.heading("gender",text="Gender")
        self.student_table.heading("dob",text="DOB")
        self.student_table.heading("email",text="Email")
        self.student_table.heading("phone",text="Phone")
        self.student_table.heading("address",text="Address")
        self.student_table.heading("teacher",text="Teacher")
        self.student_table.heading("photo",text="PhotoSamplestatus")
        self.student_table["show"] = "headings"

        self.student_table.column("dep",width=100)
        self.student_table.column("course",width=100)
        self.student_table.column("year",width=100)
        self.student_table.column("sem",width=100)
        self.student_table.column("id",width=100)
        self.student_table.column("name",width=100)
        self.student_table.column("div",width=100)
        self.student_table.column("rollno",width=100)
        self.student_table.column("gender",width=100)
        self.student_table.column("dob",width=100)
        self.student_table.column("email",width=100)
        self.student_table.column("phone",width=100)
        self.student_table.column("address",width=100)
        self.student_table.column("teacher",width=100)
        self.student_table.column("photo",width=150)

        self.student_table.pack(fill=BOTH,expand=1)
        self.student_table.bind("<ButtonRelease>",self.get_cursor)
        self.fetch_data()



    #=============Function declaration===============
    def add_data(self):
        if self.var_dep.get()=="Select Department" or self.var_std_name.get()=="" or self.var_std_id.get()=="":
            messagebox.showerror("Error","All Fields are required",parent=self.root)
        else:
            try:
                conn = mysql.connector.connect(host="localhost",username="root",password="root",database="face_recognizer")
                my_cursor = conn.cursor()
                my_cursor.execute(
                    "insert into students_data values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                    (
                        self.var_dep.get(),
                        self.var_course.get(),
                        self.var_year.get(),
                        self.var_semester.get(),
                        self.var_std_id.get(),
                        self.var_std_name.get(),
                        self.var_div.get(),
                        self.var_roll.get(),
                        self.var_gender.get(),
                        self.var_dob.get(),
                        self.var_email.get(),
                        self.var_phone.get(),
                        self.var_address.get(),
                        self.var_teacher.get(),
                        self.var_radio1.get()
                    )
                )

                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success","Students details has been added successfully",parent=self.root)
            except Exception as es:
                messagebox.showerror("Error",f"Due To :{str(es)}",parent=self.root)


    #=========Fetch Data================
    def fetch_data(self):
        conn = mysql.connector.connect(host="localhost",username="root",password="root",database="face_recognizer")
        my_cursor = conn.cursor()
        my_cursor.execute("Select * from students_data")
        data = my_cursor.fetchall()

        if len(data)!=0:
            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert("",END,values=i)
            conn.commit()
        conn.close()


    #==========get cursor================
    def get_cursor(self,event=""):
        cursor_focus = self.student_table.focus()
        content = self.student_table.item(cursor_focus)
        data = content['values']

        self.var_dep.set(data[0])
        self.var_course.set(data[1])
        self.var_year.set(data[2])
        self.var_semester.set(data[3])
        self.var_std_id.set(data[4])
        self.var_std_name.set(data[5])
        self.var_div.set(data[6])
        self.var_roll.set(data[7])
        self.var_gender.set(data[8])
        self.var_dob.set(data[9])
        self.var_email.set(data[10])
        self.var_phone.set(data[11])
        self.var_address.set(data[12])
        self.var_teacher.set(data[13])
        self.var_radio1.set(data[14])


    #==========Update Function============
    def update_data(self):
        if self.var_dep.get()=="Select Department" or self.var_std_name.get()=="" or self.var_std_id.get()=="":
            messagebox.showerror("Error","All Fields are required",parent=self.root)
        else:
            try:
                update = messagebox.askyesno("Update","Do you want to update this student details?",parent=self.root)
                if update > 0:
                    conn = mysql.connector.connect(host="localhost",username="root",password="root",database="face_recognizer")
                    my_cursor = conn.cursor()
                    my_cursor.execute(
                        """UPDATE students_data SET `Dep`=%s,`Course`=%s,`Year`=%s,`Semester`=%s,`Name`=%s,`Div`=%s,`Roll`=%s,`Gender`=%s,`Dob`=%s,`Email`=%s,`Phone`=%s,`Address`=%s,`Teacher`=%s,`PhotoSample`=%s WHERE `Student_Id`=%s""",(
                            self.var_dep.get(),
                            self.var_course.get(),
                            self.var_year.get(),
                            self.var_semester.get(),
                            self.var_std_name.get(),   
                            self.var_div.get(),
                            self.var_roll.get(),
                            self.var_gender.get(),
                            self.var_dob.get(),
                            self.var_email.get(),
                            self.var_phone.get(),
                            self.var_address.get(),
                            self.var_teacher.get(),
                            self.var_radio1.get(),
                            "Yes",
                            self.var_std_id.get(),
                        )
                    )


                else:
                    if not update:
                        return
                messagebox.showinfo("Update","Student details update successfully.",parent=self.root)
                conn.commit()
                self.fetch_data()
                conn.close()
            except Exception as es:
                messagebox.showerror("Error",f"Due To :{str(es)}",parent=self.root) 



    #============Delete Function===================
    def delete_data(self):
        if self.var_std_id.get()=="":
            messagebox.showerror("Error","Student id must be required",parent=self.root)
        else:
            try:
                delete = messagebox.askyesno("Student delete page","Do you want to delete this student data?",parent=self.root)
                if delete > 0:
                    conn = mysql.connector.connect(host="localhost",username="root",password="root",database="face_recognizer")
                    my_cursor = conn.cursor()
                    sql = "delete from students_data where Student_Id=%s"
                    val = (self.var_std_id.get(),)
                    my_cursor.execute(sql,val)
                else:
                    if not delete:
                        return
                
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Delete","Successfuly deleted student details",parent=self.root)

            except Exception as es:
                messagebox.showerror("Error",f"Due To :{str(es)}",parent=self.root) 

    

    #===========Reset Function===============
    def reset_data(self):
        self.var_dep.set("Select Department")
        self.var_course.set("Select Course")
        self.var_year.set("Select Year")
        self.var_semester.set("Select Semester")
        self.var_std_id.set("")
        self.var_std_name.set("")
        self.var_div.set("Select Division")
        self.var_roll.set("")
        self.var_gender.set("Male")
        self.var_dob.set("")
        self.var_email.set("")
        self.var_phone.set("")
        self.var_address.set("")
        self.var_teacher.set("")
        self.var_radio1.set("")




    #============Generate dataset take photo sample========================
    # def generate_dataset(self):
    #     if self.var_dep.get()=="Select Department" or self.var_std_name.get()=="" or self.var_std_id.get()=="":
    #         messagebox.showerror("Error","All Fields are required",parent=self.root)
    #     else:
    #         try:
    #             conn = mysql.connector.connect(host="localhost",username="root",password="root",database="face_recognizer")
    #             my_cursor = conn.cursor()

    #             my_cursor.execute("SELECT * FROM students_data WHERE Student_Id=%s", (self.var_std_id.get(),))
    #             result = my_cursor.fetchone()

    #             if result is None:
    #                 my_cursor.execute(
    #                     """insert into students_data (`Dep`,`Course`,`Year`,`Semester`,`Student_Id`,`Name`,`Div`,`Roll`,`Gender`,`Dob`,`Email`,`Phone`,`Address`,`Teacher`,`PhotoSample`)
    #                     values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    #                 """,(
    #                         self.var_dep.get(),
    #                         self.var_course.get(),
    #                         self.var_year.get(),
    #                         self.var_semester.get(),
    #                         self.var_std_id.get(),
    #                         self.var_std_name.get(),
    #                         self.var_div.get(),
    #                         self.var_roll.get(),
    #                         self.var_gender.get(),
    #                         self.var_dob.get(),
    #                         self.var_email.get(),
    #                         self.var_phone.get(),
    #                         self.var_address.get(),
    #                         self.var_teacher.get(),
    #                         "Yes"
    #                     )
    #                 )
    #             else:
    #                 my_cursor.execute(
    #                     "UPDATE students_data SET `Dep`=%s,`Course`=%s,`Year`=%s,`Semester`=%s,`Name`=%s,`Div`=%s,`Roll`=%s,`Gender`=%s,`Dob`=%s,`Email`=%s,`Phone`=%s,`Address`=%s,`Teacher`=%s,`PhotoSample`=%s WHERE `Student_Id`=%s",(
    #                             self.var_dep.get(),
    #                             self.var_course.get(),
    #                             self.var_year.get(),
    #                             self.var_semester.get(),
    #                             self.var_std_name.get(),   
    #                             self.var_div.get(),
    #                             self.var_roll.get(),
    #                             self.var_gender.get(),
    #                             self.var_dob.get(),
    #                             self.var_email.get(),
    #                             self.var_phone.get(),
    #                             self.var_address.get(),
    #                             self.var_teacher.get(),
    #                             self.var_radio1.get(),
    #                             "Yes",
    #                             self.var_std_id.get(),
    #                     )
    #                 )
    #             conn.commit()
    #             self.fetch_data()
    #             conn.close()


    #             #===========Load predefined data on face fronalas from opencv====================
    #             face_classifier = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

    #             def face_cropped(img):
    #                 gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    #                 faces = face_classifier.detectMultiScale(gray,1.3,5)
    #                 #scalling factor=3
    #                 #minimum nabour =5

    #                 for (x,y,w,h) in faces:
    #                     face_cropped = img[y:y+h, x:x+w]
    #                     return face_cropped
                
    #             cap = cv2.VideoCapture(0)
    #             img_id =0
    #             while True:
    #                 ret,my_frame = cap.read()
    #                 if face_cropped(my_frame) is not None:
    #                     img_id +=1
    #                     face = cv2.resize(face_cropped(my_frame),(450,450))
    #                     face = cv2.cvtColor(face,cv2.COLOR_BGR2GRAY)
    #                     file_name_path = "Data/user." + str(id) + "." + str(img_id) + ".jpg"
    #                     cv2.imwrite(file_name_path,face)
    #                     cv2.putText(face,str(img_id),(50,50),cv2.FONT_HERSHEY_COMPLEX,2,(0,255,0),2)
    #                     cv2.imshow("Croped Face",face)

    #                 if cv2.waitKey(1)==13 or int(img_id)==100:
    #                     break
    #             cap.release()
    #             cv2.destroyAllWindows()
    #             messagebox.showinfo("Result","Generating dataset completed!!!")
    #         except Exception as es:
    #             messagebox.showerror("Error",f"Due To :{str(es)}",parent=self.root)

    def generate_dataset(self):
        if self.var_dep.get() == "Select Department" or self.var_std_name.get() == "" or self.var_std_id.get() == "":
            messagebox.showerror("Error", "All Fields are required", parent=self.root)
        else:
            try:
                conn = mysql.connector.connect(host="localhost", username="root", password="root", database="face_recognizer")
                my_cursor = conn.cursor()

                # ✅ Check if this student ID already exists
                my_cursor.execute("SELECT * FROM students_data WHERE Student_Id=%s", (self.var_std_id.get(),))
                result = my_cursor.fetchone()

                if result is None:
                    # 🔹 Insert new student record if not exists
                    my_cursor.execute("""
                        INSERT INTO students_data 
                        (`Dep`,`Course`,`Year`,`Semester`,`Student_Id`,`Name`,`Div`,`Roll`,`Gender`,`Dob`,`Email`,`Phone`,`Address`,`Teacher`,`PhotoSample`)
                        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                    """, (
                        self.var_dep.get(),
                        self.var_course.get(),
                        self.var_year.get(),
                        self.var_semester.get(),
                        self.var_std_id.get(),
                        self.var_std_name.get(),
                        self.var_div.get(),
                        self.var_roll.get(),
                        self.var_gender.get(),
                        self.var_dob.get(),
                        self.var_email.get(),
                        self.var_phone.get(),
                        self.var_address.get(),
                        self.var_teacher.get(),
                        "Yes"
                    ))
                else:
                    # 🔹 Update existing record
                    my_cursor.execute("""
                        UPDATE students_data 
                        SET `Dep`=%s,`Course`=%s,`Year`=%s,`Semester`=%s,`Name`=%s,`Div`=%s,`Roll`=%s,`Gender`=%s,`Dob`=%s,`Email`=%s,`Phone`=%s,`Address`=%s,`Teacher`=%s,`PhotoSample`=%s
                        WHERE `Student_Id`=%s
                    """, (
                        self.var_dep.get(),
                        self.var_course.get(),
                        self.var_year.get(),
                        self.var_semester.get(),
                        self.var_std_name.get(),
                        self.var_div.get(),
                        self.var_roll.get(),
                        self.var_gender.get(),
                        self.var_dob.get(),
                        self.var_email.get(),
                        self.var_phone.get(),
                        self.var_address.get(),
                        self.var_teacher.get(),
                        "Yes",
                        self.var_std_id.get()
                    ))

                conn.commit()
                self.fetch_data()
                conn.close()

                # ====== FACE CAPTURE PART ======
                face_classifier = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

                def face_cropped(img):
                    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                    faces = face_classifier.detectMultiScale(gray, 1.3, 5)
                    for (x, y, w, h) in faces:
                        face_cropped = img[y:y+h, x:x+w]
                        return face_cropped

                cap = cv2.VideoCapture(0)
                img_id = 0
                while True:
                    ret, my_frame = cap.read()
                    if face_cropped(my_frame) is not None:
                        img_id += 1
                        face = cv2.resize(face_cropped(my_frame), (450, 450))
                        face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
                        file_name_path = f"Data/user.{self.var_std_id.get()}.{img_id}.jpg"
                        cv2.imwrite(file_name_path, face)
                        cv2.putText(face, str(img_id), (50, 50), cv2.FONT_HERSHEY_COMPLEX, 2, (0, 255, 0), 2)
                        cv2.imshow("Cropped Face", face)

                    if cv2.waitKey(1) == 13 or int(img_id) == 100:
                        break

                cap.release()
                cv2.destroyAllWindows()
                messagebox.showinfo("Result", "Generating dataset completed successfully!", parent=self.root)

            except Exception as es:
                messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)



if __name__ == "__main__":
    root=Tk()
    obj = Student(root) 
    root.mainloop()