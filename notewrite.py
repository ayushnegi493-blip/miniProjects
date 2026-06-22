

import tkinter as tk
from tkinter import filedialog,messagebox
root=tk.Tk()
root.title("ayush notepad")
root.geometry("800x600")

# create text area
text=tk.Text(
    root,
    wrap=tk.WORD,
    font=("Comic Sans",12)
)
text.pack(expand=True, fill=tk.BOTH)

#create a function named as new file
def new_file():
    text.delete(1.0, tk.END)

#create a function named as open file
def open_file():
    file_path= filedialog.askopenfilename(
        filetypes=[("textfile","*.txt")]
    )
    if file_path:
        with open(file_path,"r") as file:
            text.delete(1.0, tk.END)
            text.insert(tk.END, file.read())

#create a function named as save file
def save_file():
    file_path=filedialog.asksaveasfilename(
        defaultextension=".txt"
    )
    if file_path:
        with open(file_path,"w") as file:
            file.write(text.get(1.0, tk.END))
            messagebox.showinfo("Info","File saved sucessfully")


#create Menu bar
menu=tk.Menu(root)
root.config(menu=menu) 

#create dropdown Menu box
file_menu=tk.Menu(menu, tearoff=0)

#create file option in Menu bar
menu.add_cascade(label="File", menu=file_menu)

# create new,open,save,exit 

file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open",command=open_file)
file_menu.add_command(label="Save",command=save_file)

file_menu.add_separator()

file_menu.add_command(label="Exit", command=root.quit)
root.mainloop()



