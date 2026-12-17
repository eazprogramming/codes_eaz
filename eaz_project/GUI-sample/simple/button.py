from tkinter  import *

root = Tk()

def myClick():
    myLabel = Label(root, text= "look I clicked the button!!")
    myLabel.pack()

myButton = Button(root, text="Click me!", padx=50, pady=50, command=myClick, fg="blue", bg= "red") #pady and padx x ay yung size tas command naman is tinatawag yung function
myButton.pack()


root.mainloop()