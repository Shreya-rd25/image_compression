import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import numpy as np
from svd_utilis import compress_color_image

window = tk.Tk()
window.title("SVD Image Compression")

selected_image = None


def load_image():

    global selected_image

    path = filedialog.askopenfilename()

    img = Image.open(path)
    img = img.resize((400,400))

    selected_image = np.array(img)

    display_image(img)


def display_image(img):

    img_tk = ImageTk.PhotoImage(img)

    panel.config(image=img_tk)
    panel.image = img_tk


def compress():

    global selected_image

    if selected_image is None:
        return

    k = int(entry.get())

    compressed,_ = compress_color_image(selected_image,k)

    img = Image.fromarray(compressed)

    display_image(img)


btn_load = tk.Button(window,text="Load Image",command=load_image)
btn_load.pack()

entry = tk.Entry(window)
entry.insert(0,"50")
entry.pack()

btn_compress = tk.Button(window,text="Compress",command=compress)
btn_compress.pack()

panel = tk.Label(window)
panel.pack()

window.mainloop()