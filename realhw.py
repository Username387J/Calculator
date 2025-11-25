from tkinter import *
import tkinter.font as font
root = Tk()
root.geometry("500x350")
root.title("Calculator")

def add():
    num1=int(entryone.get())
    num2=int(entrytwo.get())
    answer=num1+num2
    answerlabel.config(text=str(answer))

def subtract():
    num1=int(entryone.get())
    num2=int(entrytwo.get())
    answer=num1-num2
    answerlabel.config(text=str(answer))

def divide():
    num1=int(entryone.get())
    num2=int(entrytwo.get())
    answer=num1/num2
    answerlabel.config(text=str(answer))

def multiply():
    num1=int(entryone.get())
    num2=int(entrytwo.get())
    answer=num1*num2
    answerlabel.config(text=str(answer))



titlelabel=Label(root,text="Calculator")
titlelabel.pack()

labelone=Label(root,text="Enter 1st number")
labelone.place(x=50, y= 35)

entryone=Entry(root,width=10)
entryone.place(x=175, y=35)

labeltwo=Label(root,text="Enter 2nd number")
labeltwo.place(x=50, y =75)

entrytwo=Entry(root,width=10)
entrytwo.place(x=175,y=75)

addbutton=Button(root,text="+",command=add)
addbutton.place(x=210,y=130)

minusbutton=Button(root,text="-",command=subtract)
minusbutton.place(x=255,y=130)

dividebutton=Button(root,text=" /",command=divide)
dividebutton.place(x=210,y=160)

multiplybutton=Button(root,text="*",command=multiply)
multiplybutton.place(x=255,y=160)


answerlabel=Label(root)
answerlabel.place(x=230,y=200)






root.mainloop()