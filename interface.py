from tkinter import Tk, ttk
import tkinter as tk
from app import convert_t   

root = Tk()
root.title("Testing title")

frm = ttk.Frame(root, padding=10)

frm.grid()

#ttk.Label(frm, text="Hola, こんにちは").grid(column=0, row=0)

#ttk.Label(frm, text="just testing another line").grid(column=0,row=1)

def update_display():
    convert_value = convert_t()
    #print (convert_value)
    
    if convert_value != None:
        display_value.set(convert_value)

display_value = tk.StringVar()

ttk.Label(frm, textvariable=display_value).grid(column=0,row=0)

root.after(100, update_display)
ttk.Button(frm, text="Exit", command=root.destroy).grid(column=2, row=3)




root = tk.Tk()
root.title("text box")

def get_text():
    user_input = entry_box.get()

    print ("user input:", user_input)


entry_box = tk.Entry(root, width=30)
entry_box.pack(pady=10)

btn = tk.Button(root, text="Ok", command=get_text)
btn.pack(pady=5)

root.mainloop()


