from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from student import Student
from train import Train
from face_recognition import Face_Recognition
import os
from attendence import Attendence

class Face_recognition_system:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        #first Image
        img = Image.open(r"college_images\first.jpg")
        #Resampling is use for high level to convert in low level image
        img = img.resize((400, 100), Image.Resampling.LANCZOS)    
        self.photoimg = ImageTk.PhotoImage(img)

        label = Label(self.root, image=self.photoimg)
        label.place(x=0,y=0,width=400,height=100)

        #second Image
        img1 = Image.open(r"college_images\second1.jpg")
        img1 = img1.resize((500, 100), Image.Resampling.LANCZOS)    
        self.photoimg1 = ImageTk.PhotoImage(img1)

        label = Label(self.root, image=self.photoimg1)
        label.place(x=400,y=0,width=500,height=100)

        #Third Image
        img2 = Image.open(r"college_images\third.jpg")
        img2 = img2.resize((400, 100), Image.Resampling.LANCZOS)    
        self.photoimg2 = ImageTk.PhotoImage(img2)

        label = Label(self.root, image=self.photoimg2)
        label.place(x=900,y=0,width=400,height=100)

        #background Image
        img3 = Image.open(r"D:\Face Recognition System\college_images\background.webp")
        img3 = img3.resize((1300, 710), Image.Resampling.LANCZOS)    
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0,y=100,width=1300,height=710)

        #title        
        title_label=Label(bg_img,text="FACE  RECOGNITION  ATTENDENCE  SYSTEM  SOFTWARE",font=("times new roman",25,"bold"),bg="white",fg="red")
        title_label.place(x=0,y=0,width=1300,height=35)

        #student button
        img4 = Image.open(r"college_images\Students.jpg")
        img4 = img4.resize((200, 180), Image.Resampling.LANCZOS)    
        self.photoimg4 = ImageTk.PhotoImage(img4)

        b1 = Button(bg_img,image=self.photoimg4,command=self.student_details,cursor="hand2")
        b1.place(x=150,y=80,width=200,height=180)

        b1_txt = Button(bg_img,text="Student Details",command=self.student_details,cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1_txt.place(x=150,y=260,width=200,height=40)

        #Face Detecter button
        img5 = Image.open(r"college_images\face_detector.jpeg")
        img5 = img5.resize((200, 180), Image.Resampling.LANCZOS)    
        self.photoimg5 = ImageTk.PhotoImage(img5)

        b2 = Button(bg_img,image=self.photoimg5,cursor="hand2",command=self.face_detect)
        b2.place(x=500,y=80,width=200,height=180)

        b2_txt = Button(bg_img,command=self.face_detect,text="Face Detecter",cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b2_txt.place(x=500,y=260,width=200,height=40)

        #Attendence Desk button
        img6 = Image.open(r"college_images\attendance1.webp")
        img6 = img6.resize((200, 180), Image.Resampling.LANCZOS)    
        self.photoimg6 = ImageTk.PhotoImage(img6)

        b3 = Button(bg_img,image=self.photoimg6,cursor="hand2",command=self.attendence)
        b3.place(x=850,y=80,width=200,height=180)

        b3_txt = Button(bg_img,command=self.attendence,text="Attendence",cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b3_txt.place(x=850,y=260,width=200,height=40)

        #Help Desk button
        # img7 = Image.open(r"college_images\help.jpeg")
        # img7 = img7.resize((180, 180), Image.Resampling.LANCZOS)    
        # self.photoimg7 = ImageTk.PhotoImage(img7)

        # b4 = Button(bg_img,image=self.photoimg7,cursor="hand2")
        # b4.place(x=1000,y=80,width=180,height=180)

        # b4_txt = Button(bg_img,text="Help",cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        # b4_txt.place(x=1000,y=260,width=180,height=40)

        #Train Data button
        img8 = Image.open(r"college_images\train_data.jpg")
        img8 = img8.resize((200, 180), Image.Resampling.LANCZOS)    
        self.photoimg8 = ImageTk.PhotoImage(img8)

        b5 = Button(bg_img,image=self.photoimg8,cursor="hand2",command=self.train_data)
        b5.place(x=150,y=360,width=200,height=180)

        b5_txt = Button(bg_img,command=self.train_data,text="Train Data",cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b5_txt.place(x=150,y=540,width=200,height=40)

        #Photoes button
        img9 = Image.open(r"college_images\photos.jpeg")
        img9 = img9.resize((200, 180), Image.Resampling.LANCZOS)    
        self.photoimg9 = ImageTk.PhotoImage(img9)

        b6 = Button(bg_img,image=self.photoimg9,cursor="hand2",command=self.open_img)
        b6.place(x=500,y=360,width=200,height=180)

        b6_txt = Button(bg_img,text="Photos",command=self.open_img,cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b6_txt.place(x=500,y=540,width=200,height=40)

        #Devloper button
        # img10 = Image.open(r"college_images\devloper.jpeg")
        # img10 = img10.resize((180, 180), Image.Resampling.LANCZOS)    
        # self.photoimg10 = ImageTk.PhotoImage(img10)

        # b7 = Button(bg_img,image=self.photoimg10,cursor="hand2")
        # b7.place(x=700,y=360,width=180,height=180)

        # b7_txt = Button(bg_img,text="Devloper",cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        # b7_txt.place(x=700,y=540,width=180,height=40)

        #Exit button
        img11 = Image.open(r"college_images\exit1.jpeg")
        img11 = img11.resize((200, 180), Image.Resampling.LANCZOS)    
        self.photoimg11 = ImageTk.PhotoImage(img11)

        b8 = Button(bg_img,image=self.photoimg11,cursor="hand2")
        b8.place(x=850,y=360,width=200,height=180)

        b8_txt = Button(bg_img,text="Exit",cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b8_txt.place(x=850,y=540,width=200,height=40)


    def open_img(self):
        os.startfile("Data")



    #=============Function button==================
    def student_details(self):
        self.new_window = Toplevel(self.root)
        self.app = Student(self.new_window)

    def train_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Train(self.new_window)

    def face_detect(self):
        self.new_window = Toplevel(self.root)
        self.app = Face_Recognition(self.new_window)

    def attendence(self):
        self.new_window = Toplevel(self.root)
        self.app = Attendence(self.new_window)


if __name__ == "__main__":
    root=Tk()
    obj = Face_recognition_system(root) 
    root.mainloop()