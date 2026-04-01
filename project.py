
from tkinter import *

# Create window
root = Tk()
root.title("Simple Calculator")

expression = ""

def press(num):
    global expression
    expression = expression + str(num)
    equation.set(expression)

def equal():
    global expression
    try:
        result = str(eval(expression))
        equation.set(result)
        expression = result
    except:
        equation.set("Error")
        expression = ""

def clear():
    global expression
    expression = ""
    equation.set("")

equation = StringVar()

# Entry box
entry = Entry(root, textvariable=equation, width=20, font=('Arial',16), bd=5)
entry.grid(row=0, column=0, columnspan=4)

# Number Buttons
Button(root, text='7', width=5, height=2, command=lambda: press(7)).grid(row=1, column=0)
Button(root, text='8', width=5, height=2, command=lambda: press(8)).grid(row=1, column=1)
Button(root, text='9', width=5, height=2, command=lambda: press(9)).grid(row=1, column=2)
Button(root, text='/', width=5, height=2, command=lambda: press('/')).grid(row=1, column=3)

Button(root, text='4', width=5, height=2, command=lambda: press(4)).grid(row=2, column=0)
Button(root, text='5', width=5, height=2, command=lambda: press(5)).grid(row=2, column=1)
Button(root, text='6', width=5, height=2, command=lambda: press(6)).grid(row=2, column=2)
Button(root, text='*', width=5, height=2, command=lambda: press('*')).grid(row=2, column=3)

Button(root, text='1', width=5, height=2, command=lambda: press(1)).grid(row=3, column=0)
Button(root, text='2', width=5, height=2, command=lambda: press(2)).grid(row=3, column=1)
Button(root, text='3', width=5, height=2, command=lambda: press(3)).grid(row=3, column=2)
Button(root, text='-', width=5, height=2, command=lambda: press('-')).grid(row=3, column=3)

Button(root, text='0', width=5, height=2, command=lambda: press(0)).grid(row=4, column=0)
Button(root, text='C', width=5, height=2, command=clear).grid(row=4, column=1)
Button(root, text='=', width=5, height=2, command=equal).grid(row=4, column=2)
Button(root, text='+', width=5, height=2, command=lambda: press('+')).grid(row=4, column=3)

root.mainloop()