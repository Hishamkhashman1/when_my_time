from tkinter import Tk, ttk
import tkinter as tk
from app import convert_t

root = tk.Tk()
root.title("main app")

frm = ttk.Frame(root, padding=10)

frm.grid()

ttk.Label(frm, text="Hola, こんにちは").grid(column=0, row=0)

ttk.Label(frm, text="current time zone").grid(column=3,row=0)
ttk.Label(frm, text=str(local_now)).grid(column=3,row=1)

ttk.Label(frm, text="Type a time zone in box below").grid(column=0,row=1)




entry_box = ttk.Entry(frm, width=30)
entry_box.grid(column=0, row=2, pady=10)

# btn = tk.Button(root, text="Ok", command=get_text)
# btn.pack(pady=5)




display_value = tk.StringVar()

ttk.Label(frm, textvariable=display_value).grid(column=0,row=3)

# user_input=""

def get_text():
    user_input = entry_box.get()

    print ("user input:", user_input)
    return user_input

def update_display():
    user_input = entry_box.get().strip()
    #print (convert_value)
    
    if not user_input:
        display_value.set("Please enter timezone")
        return

    convert_value = convert_t(user_input)
    display_value.set(convert_value)
# root.after(100, update_display)

ttk.Button(frm, text="Ok", command=update_display).grid(column=0, row=4, pady=5)

ttk.Button(frm, text="exit", command=root.destroy).grid(column=2, row=4)





root.mainloop()


