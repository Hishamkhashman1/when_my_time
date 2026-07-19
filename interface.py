from tkinter import Tk, ttk

root = Tk()

frm = ttk.Frame(root, padding=10)

frm.grid()

ttk.Label(frm, text="Hola, こんにちは").grid(column=0, row=0)

ttk.Button(frm, text="Exit", command=root.destroy).grid(column=1, row=0)

root.mainloop()


