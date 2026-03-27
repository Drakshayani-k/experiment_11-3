#24331A05D4
# demonstrating pack(), grid(), and place() geometry managers
from tkinter import *
root=Tk()
root.title("Tkinter Geometry Methods")
root.geometry("400x300")
frame1=Frame(root)
frame1.pack(pady=10)
label1=Label(frame1,text="This label uses pack()",bg="lightblue")
label1.pack()
frame2=Frame(root)
frame2.pack(pady=10)
label2=Label(frame2,text="Name:",bg="lightgreen")
label2.grid(row=0,column=0,padx=10,pady=10)
entry1=Entry(frame2)
entry1.grid(row=0,column=1,padx=10,pady=10)
button1=Button(root,text="Submit")
button1.place(x=160,y=200)
root.mainloop()