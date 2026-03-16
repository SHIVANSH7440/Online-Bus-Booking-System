from tkinter import *
root=Tk()
root.title("Project")
root.configure(bg="misty rose")
root.geometry('1920x1080')
img=PhotoImage(file='bus32.png')
Label(root,image=img,bg='misty rose').pack(pady=50)
Label(root,text='ONLINE BOOKING SYSTEM',bg='green2',relief='raised',font='0').pack()
