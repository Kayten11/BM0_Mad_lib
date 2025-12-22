from tkinter import *
#need to install on all machines
from tkmacosx import Button


# Create the main window
root = Tk()
root.title("Color Game")
#Set size of window
root.geometry("400x400")
background = Canvas(root,background='black',height=400,width=900)
Buttons = Button(root,background='white',height=160,width=0)
space = Button(root,background='white',height=20,width=0)
spaces = Button(root,background='white',height=20,width=0)
spaced = Button(root,background='white',height=20,width=0)
Tags_button = Button(root, text="Tags", background='brown',height=60,width=230)
Projects_button = Button(root, text="Projects", background='brown',height=60,width=230)
Dates_button = Button(root, text="Date", background='brown',height=60,width=230)
T = Text(root,background='grey')

T.grid(row=1,column=3,rowspan=7)
Buttons.grid(row=1,column=1)
Tags_button.grid(row=2,column=2)
space.grid(row=3,column=1)
Projects_button.grid(row=4,column=2)
spaces.grid(row=5,column=1)
Dates_button.grid(row=6,column=2)
spaced.grid(row=7,column=1)
background.grid(row=1,column=1,rowspan=8,columnspan=5)
root.mainloop()