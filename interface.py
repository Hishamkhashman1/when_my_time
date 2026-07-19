from tkinter import Tk, ttk
import tkinter as tk

root = Tk()
root.title("Testing title")

frm = ttk.Frame(root, padding=10)

frm.grid()

ttk.Label(frm, text="Hola, こんにちは").grid(column=0, row=0)

ttk.Label(frm, text="just testing another line").grid(column=0,row=1)

ttk.Button(frm, text="Exit", command=root.destroy).grid(column=2, row=3)

root = tk.Tk()
root.title("text box")

def get_text():
    user_input = entry_box.get()

    print ("user input:", user_input)


entry_box = tk.Entry(root, width=30)
entry_box.pack(pady=10)

btn = tk.Button(root, text="Get Input", command=get_text)
btn.pack(pady=5)

root.mainloop()


