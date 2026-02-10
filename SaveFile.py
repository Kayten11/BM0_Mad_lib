from tkinter import *
#need to install on all machines
from tkmacosx import Button

def saveFile():
	with open("demofiles.txt","w") as f:
		f.write(T.get('1.0',END))
		
def loadFile():
	with open("demofiles.txt","r") as f:
		content = f.read()
		T.insert(END,content)

root = Tk()
root.title("Color Game")
#Set size of window
root.geometry("400x400")

T = Text(root,background='white',height='20',width='50')
save = Button(root, text="save file", background='green',command=loadFile)
write = Button(root, text="write file", background='green',command=saveFile)



T.grid(row=1,columnspan=3)
save.grid(row=2,column=0)
write.grid(row=2,column=2)
root.mainloop()