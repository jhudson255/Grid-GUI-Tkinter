import tkinter as tk

#root config
root = tk.Tk()
root.geometry("500x500")
root.title("Form")





for i in range(3):
    root.rowconfigure(i, weight=1)
for i in range(3):
    root.columnconfigure(i, weight=1)

#widgets
title = tk.Label(root, text="Survey",
                 bg="white", fg="black",
                 relief="solid",
                 font=("Comic Sans", 30, "bold", "italic"))

title.grid(row=0, column=0,
           columnspan=4, sticky="ew")

mult_choice1 = tk.Checkbutton(root)

root.mainloop()
