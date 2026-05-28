import tkinter as tk
from tkinter import messagebox


root = tk.Tk()
root.title("JHALAK's Smart Calculator") 
root.geometry("320x420")
root.configure(bg="#1e1e1e")

expression = ""
input_text = tk.StringVar()


def click(item):
    global expression
    if item == "=":
        try:
            expression = str(eval(expression))
        except:
            messagebox.showerror("Error", "wrong input")
            expression = ""
    elif item == "C": 
        expression = ""
    else: 
        expression += str(item)
    input_text.set(expression)


tk.Entry(root, font=('Verdana', 20, 'bold'), textvariable=input_text, 
         bg="#2d2d2d", fg="#00ff00", justify='right', bd=12).pack(pady=20, fill="x", padx=10)


f = tk.Frame(root, bg="#1e1e1e")
f.pack()

btns = ['C', '/', '*', '-', '7', '8', '9', '+', '4', '5', '6', '=', '1', '2', '3', '0', '.']

r, c = 0, 0
for b in btns:
    clr = "#ff3b30" if b == 'C' else "#4cd964" if b == '=' else "#ff9500" if b in '+-*/' else "#333333"
    
   
    tk.Button(f, text=b, width=5, height=2, bg=clr, fg="white", 
              font=('Verdana', 12, 'bold'), 
              command=lambda x=b: click(x)).grid(row=r, column=c, padx=3, pady=3)
    
    c += 1
    if c > 3: 
        c = 0
        r += 1
root.mainloop()