import tkinter as tk
import time
from PIL import Image, ImageTk

#main window
root=tk.Tk()
root.title("Photo slide show")
root.geometry("900x900")

# List of Image Path
image_paths=[
    r"\Users\ayush\Downloads\Telegram Desktop/photo_2026-06-05_07-47-10.jpg",
    r"\Users\ayush\Downloads\Telegram Desktop/photo_2026-06-05_07-47-17.jpg",
    r"\Users\ayush\Downloads\Telegram Desktop/photo_2026-06-05_07-47-23.jpg",
   
]

image_size=(700,700)
images=[]
for path in image_paths:
    img= Image.open(path)
    img=img.resize(image_size)
    images.append(img) # adding each image in the list

# convert PIL images into Tkinter Compatible image 
final_images=[]
for img in images:
    photo=ImageTk.PhotoImage(img) 
    final_images.append(photo)

# Label widget to keep photo
image_label=tk.Label(root)
image_label.pack(pady=30)

#slideShow funciton

def start_slideshow():
    for photo in final_images:
        image_label.config(image=photo)
        image_label.image=photo
        root.update()
        time.sleep(2)

# Button
play_Button=tk.Button(
    root,
    text="Play the slide show",
    font=("Arial",17),
    command=start_slideshow

)

play_Button.pack(pady=40)

root.mainloop() # this is to keep the window open

