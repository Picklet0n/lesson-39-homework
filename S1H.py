from tkinter import * 

root = Tk()
root.title("Multiplier")
root.geometry("400x300")

def calculate():
    try:
        c = int(e1.get())*int(e2.get())
        result.config(text=f"Anser: {c}")
    except:
        pass

lbl1 = Label(root,text = "Enter 2 Numbers and press calculate.")
lbl2 = Label(root,text = "Number 1:")
e1 = Entry(root)
lbl3 = Label(root,text = "Number 2:")
e2 = Entry(root)

lbl1.pack()
lbl2.pack()
e1.pack()
lbl3.pack()
e2.pack()
    
btn = Button(text = "calculate", command = calculate)
btn.pack()

calculate()
result=Label(text="Answer: ",fg="black")
result.pack()
root.mainloop()