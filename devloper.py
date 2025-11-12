from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import numpy as np

class Devloper:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        title_label=Label(self.root,text="Devloper",font=("times new roman",45,"bold"),bg="white",fg="green")
        title_label.place(x=0,y=0,width=1300,height=60)

        img1 = Image.open(r"college_images\dev.jpg")
        img1 = img1.resize((1300,680), Image.Resampling.LANCZOS)    
        self.photoimg1 = ImageTk.PhotoImage(img1)

        label = Label(self.root, image=self.photoimg1)
        label.place(x=0,y=60,width=1300,height=680)

        #Main Frame
        main_frame = Frame(label,bd=2,bg="white")
        main_frame.place(x=750,y=5,width=500,height=500)




if __name__ == "__main__":
    root=Tk()
    obj = Devloper(root) 
    root.mainloop()