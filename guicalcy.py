import tkinter as tk
import math
from importlib.metadata import pass_none

calculation = ""

def sqrt():
    global calculation
    try:
        calculation = str(math.sqrt(float(calculation)))
        text_r.delete(1.0, "end")
        text_r.insert(1.0, calculation)

    except:
        text_r.delete(1.0, "end")
        text_r.insert(1.0, "error")

def add_to_calculation(symbol):
    global calculation
    calculation += str(symbol)
    text_r.delete(1.0, "end")
    text_r.insert(1.0, calculation)

def evaluate_calculation():
    global calculation
    try:
        result = str(eval(calculation))
        calculation = ""
        text_r.delete(1.0, "end")
        text_r.insert(1.0, result)
    except:
        clear_field()
        text_r.insert(1.0, "error")
        pass


def clear_field():
    global calculation
    calculation = ""
    text_r.delete(1.0, "end")


root = tk.Tk()
root.title("vinay's calculator")
root.geometry("300x275")
text_r = tk.Text(root, height=2,width=16, font=("Arial",24))
text_r.grid(columnspan=5)
b_1 = tk.Button(root, text="1", command=lambda : add_to_calculation(1), width=5, font="Arial")
b_1.grid(row=2, column=1)
b_2 = tk.Button(root, text="2", command=lambda : add_to_calculation(2), width=5, font="Arial")
b_2.grid(row=2, column=2)
b_3 = tk.Button(root, text="3", command=lambda : add_to_calculation(3), width=5, font="Arial")
b_3.grid(row=2, column=3)
b_4 = tk.Button(root, text="4", command=lambda : add_to_calculation(4), width=5, font="Arial")
b_4.grid(row=3, column=1)
b_5 = tk.Button(root, text="5", command=lambda : add_to_calculation(5), width=5, font="Arial")
b_5.grid(row=3, column=2)
b_6 = tk.Button(root, text="6", command=lambda : add_to_calculation(6), width=5, font="Arial")
b_6.grid(row=3, column=3)
b_7 = tk.Button(root, text="7", command=lambda : add_to_calculation(7), width=5, font="Arial")
b_7.grid(row=4, column=1)
b_8 = tk.Button(root, text="8", command=lambda : add_to_calculation(8), width=5, font="Arial")
b_8.grid(row=4, column=2)
b_9 = tk.Button(root, text="9", command=lambda : add_to_calculation(9), width=5, font="Arial")
b_9 .grid(row=4, column=3)
b_0 = tk.Button(root, text="0", command=lambda : add_to_calculation(0), width=10, font="Arial")
b_0 .grid(row=5, column=2)
b_10 = tk.Button(root, text="+", command=lambda : add_to_calculation("+"), width=5, font="Arial")
b_10 .grid(row=2, column=4)
b_11 = tk.Button(root, text="-", command=lambda : add_to_calculation("-"), width=5, font="Arial")
b_11 .grid(row=3, column=4)
b_12 = tk.Button(root, text="x", command=lambda : add_to_calculation("*"), width=5, font="Arial")
b_12 .grid(row=4, column=4)
b_13 = tk.Button(root, text="/", command=lambda : add_to_calculation("/"), width=5, font="Arial")
b_13 .grid(row=5, column=4)
b_14 = tk.Button(root, text=")", command=lambda : add_to_calculation(")"), width=5, font="Arial")
b_14 .grid(row=5, column=3)
b_15 = tk.Button(root, text="(", command=lambda : add_to_calculation("("), width=5, font="Arial")
b_15 .grid(row=5, column=1)
b_16 = tk.Button(root, text="=", command=lambda : evaluate_calculation(), width=5, font="Arial")
b_16 .grid(row=6, column=1)
b_clear = tk.Button(root, text="clear", command=clear_field, width=5, font="Arial")
b_clear .grid(row=6, column=2)
b_sq = tk.Button(root, text="sq", command=sqrt, width=5, font="Arial")
b_sq .grid(row=6, column=3)
b_17 = tk.Button(root, text=".", command=lambda : add_to_calculation("."), width=5, font="Arial")
b_17 .grid(row=6, column=4)

root.mainloop()
