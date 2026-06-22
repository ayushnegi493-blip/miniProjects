import tkinter as tk
import calendar
from tkinter import messagebox

root = tk.Tk() # create main window 
# now put furnitures(widgets) inside it
root.title("Ayush Calendar")
root.geometry("900x700")

# Function to show calendar
def show_calendar():
    year = entry.get().strip()

    if not year:
        messagebox.showwarning("Warning", "Please enter a year")
        return 

    if year.isdigit():
        cal = calendar.calendar(int(year))

        text.delete("1.0", tk.END)
        text.insert(tk.END, cal)
    else:
        messagebox.showerror("Error", "Please enter a valid year")

# create Heading
heading = tk.Label(
    root,
    text="Calendar Application",
    font=("Comic Sans MS", 18, "bold")
)
heading.pack(pady=10) # means 10 pixels above and below

# Create Frame for Entry and Buttons
frame = tk.Frame(root)
frame.pack(pady=10) # this use must

# create Label
label = tk.Label(
    frame,
    text="Enter Year:",
    font=("Arial", 12)
)
label.grid(row=0, column=0, padx=5)

# creat Entry box
entry = tk.Entry(
    frame,
    font=("Arial", 12),
    width=15
)
entry.grid(row=0, column=1, padx=5)

# Show Button
show_btn = tk.Button(
    frame,
    text="Show Calendar",
    command=show_calendar
)
show_btn.grid(row=0, column=2, padx=5)

# Clear Button



# Function to clear everything
def clear_calendar():
    entry.delete(0, tk.END)
    text.delete("1.0", tk.END) # clear text area( remove calendar from textbox)
clear_btn = tk.Button(
    frame,
    text="Clear",
    command=clear_calendar
)
clear_btn.grid(row=0, column=3, padx=5)

# Text Area
text = tk.Text(
    root,
    font=("Courier New", 10),
    wrap=tk.NONE
)
text.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

# Scrollbar
scroll = tk.Scrollbar(text)
scroll.pack(side=tk.RIGHT, fill=tk.Y)

text.config(yscrollcommand=scroll.set)
scroll.config(command=text.yview)

root.mainloop()

