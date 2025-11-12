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

class Face_Recognition:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        title_label=Label(self.root,text="Face Recognition",font=("times new roman",40,"bold"),bg="white",fg="green")
        title_label.place(x=0,y=0,width=1300,height=60)

        #Image 1
        img1 = Image.open(r"college_images\face_detector1.jpg")
        img1 = img1.resize((600,670), Image.Resampling.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        label = Label(self.root, image=self.photoimg1)
        label.place(x=0,y=60,width=600,height=670)

        #Image 2
        img2 = Image.open(r"college_images\facial_recognition_system_identification_digital_id_security_scanning_thinkstock_858236252_3x3-100740902-large.jpg")
        img2 = img2.resize((700,670), Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        label = Label(self.root, image=self.photoimg2)
        label.place(x=600,y=60,width=700,height=670)  

        #Face Detector Button
        b1_txt = Button(self.root,command=self.face_recognition,text="Face Detector",cursor="hand2",font=("times new roman",15,"bold"),bg="green",fg="white")
        b1_txt.place(x=880,y=650,width=140,height=40)

    #============Attendance===============
    def mark_attendence(self,i,r,n,d):
        with open("attendence.csv","r+",newline="\n") as f:
            myDataList = f.readlines()
            name_list = []
            for line in myDataList:
                entry = line.split((","))
                name_list.append(entry[0])
            if((i not in name_list) and (r not in name_list) and (n not in name_list) and (d not in name_list)):
                now = datetime.now()
                d1 = now.strftime("%d%m%Y")
                dtString = now.strftime("%H:%M:%S")
                f.writelines(f"\n{i},{r},{n},{d},{dtString},{d1},Present")




    #============Face Recognition================
    def face_recognition(self):
        def draw_boundry(img,classifier,scaleFactor,minNeibhours,color,text,clf):
            gray_image = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_image,scaleFactor,minNeibhours)

            coord =[]

            for (x,y,w,h) in features:
                cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),3)
                id,predict = clf.predict(gray_image[y:y+h,x:x+w])
                confidence = int(100*(1-predict/300))

                conn = mysql.connector.connect(host="localhost",username="root",password="root",database="face_recognizer")
                my_cursor = conn.cursor()

                my_cursor.execute("select Name from students_data where Student_Id="+str(id))
                n = my_cursor.fetchone()
                n = "+".join(n) if n else "Unknown"

                my_cursor.execute("select Roll from students_data where Student_Id="+str(id))
                r = my_cursor.fetchone()
                r = "+".join(r) if r else "Unknown"

                my_cursor.execute("select Dep from students_data where Student_Id="+str(id))
                d = my_cursor.fetchone()
                d = "+".join(d) if d else "Unknown"

                my_cursor.execute("select Student_Id from students_data where Student_Id="+str(id))
                i = my_cursor.fetchone()
                i = "+".join(i) if d else "Unknown"

                conn.close()
                
                if confidence > 77:
                    cv2.putText(img,f"Student_Id:{i}",(x,y-75),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)   
                    cv2.putText(img,f"Roll:{r}",(x,y-55),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    cv2.putText(img,f"Name:{n}",(x,y-30),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    cv2.putText(img,f"Department:{d}",(x,y-5),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    self.mark_attendence(i,r,n,d)
                    
                else:
                    cv2.rectangle(img,(x,y),(x+w,y+h),(0,0,255),3)
                    cv2.putText(img,"Unknown Face",(x,y-55),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)

                coord = [x,y,w,h]

            return coord
        
        def recognize(img,clf,faceCascade):
            coord = draw_boundry(img,faceCascade,1.1,10,(255,255,255),"Face",clf)
            return img
        
        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")
        
        video_capt = cv2.VideoCapture(0)
        if not video_capt.isOpened():
            messagebox.showerror("Error", "Cannot access camera. Please check connection.")
            return

        while True:
            ret,img = video_capt.read()
            if not ret or img is None:
                print("Failed to grab frame from camera.")
                break

            img = recognize(img,clf,faceCascade)
            cv2.imshow("Welcome To Face Recognition",img)

            if cv2.waitKey(1)==13:
                break
            
        video_capt.release()
        cv2.destroyAllWindows()

        
        

if __name__ == "__main__":
    root=Tk()
    obj = Face_Recognition(root) 
    root.mainloop()