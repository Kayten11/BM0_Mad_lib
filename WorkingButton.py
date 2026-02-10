from tkinter import *

from tkmacosx import Button




def Change1():
	Label1.config(text="update1")
def Change2():
	Label2.config(text="update1")
def Change3():
	Label3.config(text="update1")
root = Tk()
root.title("Color Game")

root.geometry("400x400")
Random_Button = Button(root, text="Random_Button")
Change_Button1 = Button(root,text="Game Change",command=Change1)
Change_Button2 = Button(root,text="Game Change",command=Change2)
Change_Button3 = Button(root,text="Game Change",command=Change3)
Label1 = Label(root, text="Label1")
Label2 = Label(root, text="Label2")
Label3 = Label(root, text="Label3")

Label1.grid(row=1,column=3)
Label2.grid(row=2,column=3)
Label3.grid(row=3,column=3)

Change_Button1.grid(row=1,column=1)
Change_Button2.grid(row=2,column=1)
Change_Button3.grid(row=3,column=1)

Random_Button.grid(row=4,column=2)
root.mainloop()