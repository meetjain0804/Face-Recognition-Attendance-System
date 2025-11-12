from tkinter import*
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import numpy as np

class Train:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        title_label=Label(self.root,text="Train Data Set",font=("times new roman",30,"bold"),bg="white",fg="green")
        title_label.place(x=0,y=0,width=1300,height=45)

        top_img = Image.open(r"college_images\second1.jpg")
        top_img = top_img.resize((1300, 710), Image.Resampling.LANCZOS)    
        self.photoimg_top = ImageTk.PhotoImage(top_img)
        
        bg_img = Label(self.root, image=self.photoimg_top)
        bg_img.place(x=0,y=45,width=1300,height=300)

        #Train button
        train_btn = Button(self.root,command=self.train_data,text="Train Data",cursor="hand2",font=("times new roman",30,"bold"),bg="green",fg="white")
        train_btn.place(x=0,y=345,width=1300,height=55)
        

        #Down Image
        down_img = Image.open(r"college_images\opencv_face_reco_more_data.jpg")
        down_img = down_img.resize((1300, 330), Image.Resampling.LANCZOS)    
        self.photoimg_down = ImageTk.PhotoImage(down_img)
 
        bg_img = Label(self.root, image=self.photoimg_down)
        bg_img.place(x=0,y=400,width=1300,height=330)

    def train_data(self):
        data_dir = ("Data")
        path = [os.path.join(data_dir,file)  for file in os.listdir(data_dir)]

        faces = []
        ids = []
        
        for image in path:
            img = Image.open(image).convert("L")    #Gray scale image
            imageNp = np.array(img,'uint8')
            id = int(os.path.split(image)[1].split('.')[1])

            faces.append(imageNp)
            ids.append(id)
            cv2.imshow("Training",imageNp)
            cv2.waitKey(1)==13
        ids = np.array(ids)


        #======Train the classifier and save=========
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces,ids)
        clf.write("classifier.xml")
        cv2.destroyAllWindows()
        messagebox.showinfo("Result","Training Dataset completed!!!")


if __name__ == "__main__":
    root=Tk()
    obj = Train(root) 
    root.mainloop()