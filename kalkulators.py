from math import*
import numbers
import string
from tkinter import*
import tkinter as tk
mansLogs=Tk()
mansLogs.title("kalkulators")
mansLogs.configure(background="grey")

def btnClick(number):
    CURRENT=e.get() #nolasa esošo skaitli
    e.delete(0,END)  # nodzēš
    newNumber=str(CURRENT)+str(number)
    e.insert(0,newNumber) #ievieto displejā
    return 0     

def Equals():
    global num2
    global num1
    num2=(float(e.get()))
    result=0
    if mathOp=="+":
        result=num1+num2
    elif mathOp=="-":
        result=num1-num2 
    elif mathOp=="*":
        result=num1*num2
    elif mathOp=="/":
        result=num1/num2
    else:
        result=0
    e.delete(0,END)
    e.insert(0,str(result))
    return 0

def btnCommand(command):
    global num1
    global mathOp
    mathOp=command #+-/*
    num1=(float(e.get()))
    e.delete(0,END)
    return 0

def Clear():
    e.delete(0,END)
    num1=0
    mathOp=""
    return 0

def sakne():
    global operator
    global num1
    global mathOp
    num1=(float(e.get()))
    num1=sqrt(num1)
    e.delete(0,END)
    e.insert(0,num1)
    return 0

def kvad():
    global operator
    global num1
    global mathOp
    num1=(float(e.get())**2)
    e.delete(0,END)
    e.insert(0,num1)
    return 0

def logoritms():
    global operator
    global num1
    global mathOp
    num1=(float(e.get()))
    num1=log(num1)
    e.delete(0,END)
    e.insert(0,str(num1))
    return 0

def min():
    global operator
    global num1
    global mathOp
    num1=-(float(e.get()))
    e.delete(0,END)
    e.insert(0,str(num1))
    return 0

#==============================================================================
btn0=Button(mansLogs, text=" 0 ",padx="40",pady="20",bd=10,font=("arial black",12),fg="white",bg="green", command=lambda:btnClick(0))
btn1=Button(mansLogs, text=" 1 ",padx="41",pady="20",bd=10,font=("arial black",12),fg="white",bg="green", command=lambda:btnClick(1))
btn2=Button(mansLogs, text=" 2 ",padx="40",pady="20",bd=10,font=("arial black",12),fg="white",bg="green", command=lambda:btnClick(2))
btn3=Button(mansLogs, text=" 3 ",padx="41",pady="20",bd=10,font=("arial black",12),fg="white",bg="green", command=lambda:btnClick(3))
btn4=Button(mansLogs, text=" 4 ",padx="41",pady="20",bd=10,font=("arial black",12),fg="white",bg="green", command=lambda:btnClick(4))
btn5=Button(mansLogs, text=" 5 ",padx="40",pady="20",bd=10,font=("arial black",12),fg="white",bg="green", command=lambda:btnClick(5))
btn6=Button(mansLogs, text=" 6 ",padx="41",pady="20",bd=10,font=("arial black",12),fg="white",bg="green", command=lambda:btnClick(6))
btn7=Button(mansLogs, text=" 7 ",padx="41",pady="20",bd=10,font=("arial black",12),fg="white",bg="green", command=lambda:btnClick(7))
btn8=Button(mansLogs, text=" 8 ",padx="40",pady="20",bd=10,font=("arial black",12),fg="white",bg="green", command=lambda:btnClick(8))
btn9=Button(mansLogs, text=" 9 ",padx="41",pady="20",bd=10,font=("arial black",12),fg="white",bg="green", command=lambda:btnClick(9))
btnSum=Button(mansLogs, text=" +",padx="40",pady="20",bd=10,font=("arial black",12),fg="white",bg="blue", command=lambda:btnCommand("+"))
btnSub=Button(mansLogs,text=" - ",padx="40",pady="20",bd=10,font=("arial black",12),fg="white",bg="blue", command=lambda:btnCommand("-"))
btnEq=Button(mansLogs,text=" =",padx="40",pady="20",bd=10,font=("arial black",12),fg="white",bg="blue", command=Equals)
btnCl=Button(mansLogs,text=" C ",padx="40",pady="20",bd=10,font=("arial black",12),fg="white",bg="red", command=Clear)
btnMu=Button(mansLogs,text=" * ",padx="40",pady="20",bd=10,font=("arial black",12),fg="white",bg="blue", command=lambda:btnCommand("*"))
btnDi=Button(mansLogs,text=" / ",padx="40",pady="20",bd=10,font=("arial black",12),fg="white",bg="blue", command=lambda:btnCommand("/"))
btnSakne=Button(mansLogs,text="Sq",padx="40",pady="20",bd=10,font=("arial black",12),fg="white",bg="blue", command=sakne)
btnKvad=Button(mansLogs,text="^2",padx="40",pady="20",bd=10,font=("arial black",12),fg="white",bg="blue", command=kvad)
btnLog=Button(mansLogs,text="log",padx="40",pady="20",bd=10,font=("arial black",12),fg="white",bg="blue", command=logoritms)
btnMi=Button(mansLogs,text="+/-",padx="40",pady="20",bd=10,font=("arial black",12),fg="white",bg="blue", command=min)

btn7.grid(row=2,column=0)
btn8.grid(row=2,column=1)
btn9.grid(row=2,column=2)
btnMu.grid(row=2,column=3)

btn4.grid(row=3,column=0)
btn5.grid(row=3,column=1)
btn6.grid(row=3,column=2)
btnSub.grid(row=3,column=3)

btn1.grid(row=4,column=0)
btn2.grid(row=4,column=1)
btn3.grid(row=4,column=2)
btnSum.grid(row=4,column=3)

btn0.grid(row=5,column=1)
btnEq.grid(row=5,column=3)
btnLog.grid(row=5,column=2)
btnMi.grid(row=5,column=0)

btnCl.grid(row=1,column=0)
btnDi.grid(row=1,column=3)
btnSakne.grid(row=1,column=2)
btnKvad.grid(row=1,column=1)
#===================================================================================================================================

e=Entry(mansLogs,width=15,bd=20,font=("Arial black",20),fg="chartreuse")
e.grid(row=0,column=0,columnspan=5)
e.config(bg="grey")



mansLogs.mainloop()