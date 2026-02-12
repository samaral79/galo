import tkinter as tk

global X
X = 1
turn = 0

def acao1():
    global turn
    if turn % 2 == 0:
        btn1.configure(text="X")
    
    else:
        btn1.configure(text="0")
    turn +=1
def acao2(): 
    global turn
    if turn % 2 == 0:
        btn2.configure(text="X")
    else:
        btn2.configure(text="0")
    turn +=1
def acao3(): 
    global turn
    if turn % 2 == 0:
        btn3.configure(text="X")
    else:
        btn3.configure(text="0")
    turn +=1     
def acao4(): 
    global turn
    if turn % 2 == 0:
        btn4.configure(text="X")
    else:
        btn4.configure(text="0")
    turn +=1
def acao5(): 
    global turn
    if turn % 2 == 0:
        btn5.configure(text="X")
    else:
        btn5.configure(text="0")
    turn +=1
def acao6():
    global turn 
    if turn % 2 == 0:
        btn6.configure(text="X")
    else:
        btn6.configure(text="0")
    turn +=1
def acao7(): 
    global turn
    if turn % 2 == 0:
        btn7.configure(text="X")
    else:
        btn7.configure(text="0")
    turn +=1
def acao8():
    global turn
    if turn % 2 == 0:
        btn8.configure(text="X")
    else:
        btn8.configure(text="0")
    turn +=1
def acao9(): 
    global turn
    if turn % 2 == 0:
        btn9.configure(text="X")
    else:
        btn9.configure(text="0")
    turn +=1

root = tk.Tk()
root.title("dalo 2.0")
root.geometry("400x400+400+100")

for i in range(3):
    root.grid_rowconfigure(i, weight=1)
    root.grid_columnconfigure(i, weight=1)

btn1 = tk.Button(root, command=acao1)
btn1.grid(row=0, column=0, sticky="nsew")

btn2 = tk.Button(root, command=acao2)
btn2.grid(row=0, column=1, sticky="nsew")

btn3 = tk.Button(root, command=acao3)
btn3.grid(row=0, column=2, sticky="nsew")

btn4 = tk.Button(root, command=acao4)
btn4.grid(row=1, column=0, sticky="nsew")

btn5 = tk.Button(root, command=acao5)
btn5.grid(row=1, column=1, sticky="nsew")

btn6 = tk.Button(root, command=acao6)
btn6.grid(row=1, column=2, sticky="nsew")

btn7 = tk.Button(root, command=acao7)
btn7.grid(row=2, column=0, sticky="nsew")

btn8 = tk.Button(root, command=acao8)
btn8.grid(row=2, column=1, sticky="nsew")

btn9 = tk.Button(root, command=acao9)
btn9.grid(row=2, column=2, sticky="nsew")
  


root.mainloop() 
"""









"""

    
    
