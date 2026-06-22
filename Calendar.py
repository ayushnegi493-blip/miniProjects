# import tkinter as tk
# import calendar
# from tkinter import messagebox

# root=tk.Tk()
# root.title("Calendar")
# root.geometry("700x500")

# def show_calendar():
#     year=entry.get().strip()

#     if not year:
#         messagebox.showwarning("warning!","please enter year")
#         return

#     if year.isdigit():
#         cal=calendar.calendar(int(year))
#         text.delete("1.0",tk.END)
#         text.insert(tk.END,cal)

#     else:
#         messagebox.showerror("Error","Please enter valid year")

# def clear_calendar():
#     entry.delete(0,tk.END)
#     text.delete("1.0",tk.END)

# # create heading

# heading=tk.Label(
#     root,
#     text="calendar application",
#     font=("Comic Sans MS",12)
# )
# heading.pack(pady=10)

# frame=tk.Frame(root)
# frame.pack(pady=10)


# # create label
# label=tk.Label(
#     frame,
#     text="Enter a year",
#     font=("Arial",11)
# )
# label.grid(row=0, column=0, padx=5)

# # create entry
# entry=tk.Entry(
#     frame,
#     font=("Arial",11),
#     width=15
# )
# entry.grid(row=0, column=1, padx=5)

# # create show button

# show_btn=tk.Button(
#     frame,
#     text="show calendar",
#     command=show_calendar,
    
# )
# show_btn.grid(row=0, column=2, padx=5)

# #create clear button
# clear_btn=tk.Button(
#     frame,
#     text="clear button",
#     command=clear_calendar
# )
# clear_btn.grid(row=0, column=3, padx=5)

# #create text area

# text=tk.Text(
#     root,
#     font=("Courier New",10),
#     wrap= tk.NONE
# )
# text.pack(expand=True, fill= tk.BOTH, padx=10, pady=10)

# # Scrollbar
# scroll = tk.Scrollbar(text)
# scroll.pack(side=tk.RIGHT, fill=tk.Y)

# text.config(yscrollcommand=scroll.set)
# scroll.config(command=text.yview)

# root.mainloop()


import tkinter as tk
import calendar
from tkinter import messagebox

root=tk.Tk()
root.title("GUI CALENDAR")
root.geometry("700x600")

def show_calendar():
    year=entry.get().strip()

    if not year:
        messagebox.showwarning("warning!"," Please enter a year")
        return
    
    if year.isdigit():
        cal=calendar.calendar(int(year))
        text.delete("1.0",tk.END)
        text.insert(tk.END, cal)

    else:
        messagebox.showerror("Error!","Please enter valid year")

def clear_calendar():
    entry.delete(0,tk.END)
    text.delete("1.0",tk.END)


# create heading

heading=tk.Label(
    root,
    text="Calendar Application",
    font=("Comic Sans MS",12)
            )
frame= tk.Frame(root)
frame.pack(pady=10)
heading.pack(pady=10) 


# create lebel

lebel=tk.Label(
    frame,
    text="Enter year",
    font=("Arial",11)

)
lebel.grid(row=0, column=0, padx=5)

# create entry

entry=tk.Entry(
    frame,
    font=('Arial',11),
    width=15

)
entry.grid(row=0, column=1, padx=5)

# show button

show_btn = tk.Button(
    frame,
    text="Show Calendar",
    command=show_calendar
)
show_btn.grid(row=0,column=2, padx=5)

# clear button

clear_btn = tk.Button(
    frame,
    text="Clear",
    command=clear_calendar
)
clear_btn.grid(row=0, column=3, padx=5)

# create text area

text=tk.Text(
    root,
    font=("Courier New",10),
    wrap=tk.NONE
)

text.pack(expand= True, fill= tk.BOTH, pady=10, padx=10)

# scroll button
scroll = tk.Scrollbar(text)
scroll.pack(side=tk.RIGHT, fill=tk.Y)

text.config(yscrollcommand=scroll.set)
scroll.config(command=text.yview)





root.mainloop()


n=5873
num=n

while num>0:
    last_digit=num%10
    print(last_digit)
    num=num//10