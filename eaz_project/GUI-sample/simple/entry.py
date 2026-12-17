from tkinter  import *


root = Tk()

#para sa input text
E = Entry(root, width=50, bg="yellow",fg="black", borderwidth=5)
E.pack()
E.insert(0, "Enter your name") #automattic meron na text sa loob ng input box



def myClick():
    myLabel = Label(root, text="Hello, " + E.get())
    myLabel.pack()

myButton = Button(root, text="Enter ur name", padx=50, pady=50, command=myClick, fg="blue", bg= "pink") #pady and padx x ay yung size tas command naman is tinatawag yung function
myButton.pack()

root.mainloop()
