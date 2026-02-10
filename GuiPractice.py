from tkinter import *
#need to install on all machines
from tkmacosx import Button

 
# Create the main window
root = Tk()
root.title("Color Game")
#Set size of window
root.geometry("400x400")

extra_button = Button(root,text="Color of LIGHT")
red_button = Button(root, text="Red", background='red')
yellow_button = Button(root, text="yellow", background='yellow')
green_button = Button(root, text="green", background='green')
label = Label(root, text="What Color is the light?")
T = Text(root,background='black',height='15', width='50')

# Place widgets in window (with pack function!)

label.grid(row=4,column=6)
red_button.grid(row=0, column=2)
extra_button.grid(row=9,column=2,rowspan=1)
yellow_button.grid(row=0, column=6)
green_button.grid(row=0, column=8)
T.grid(row=11, column=6,columnspan=4)
# Start the GUI event loop
root.mainloop()