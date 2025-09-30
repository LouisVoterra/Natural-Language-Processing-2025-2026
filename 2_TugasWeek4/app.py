# Import Libraries
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import requests
from io import BytesIO
from backend import create_context, crawl_data
import cv2

# Function Load Image
def load_image_from_url(url, maxsize = (200, 200)):
    try:
        resp = requests.get(url, timeout = 5)
        img = Image.open(BytesIO(resp.content))
        img.thumbnail(maxsize)
        return ImageTk.PhotoImage(img)
    except Exception as e:
        print(f"Gagal load gambar: {e}")
        return None
    
def load_video_from_ulr(url, maxsize = (200,200)):
    try:
       video =  cv2.VideoCapture(url)
       while(True):
           ret, frame, video.read()
           if frame is not None:
               
    except Exception as e:
        print(f"Gagal load video: {e}")
        return None

# Function Crawl Action
def crawl_action():
    mode = combo.get()
    keyword = entry.get()
    hasil = crawl_data(ctx, mode, keyword)
    for w in output_frame.winfo_children():
        w.destroy()
    for i, item in enumerate(hasil, start = 1):
        img_url, komentar = item.get("gambar"), item.get("komentar", [])
        if img_url:
            img = load_image_from_url(img_url)
            if img:
                lbl = tk.Label(output_frame, image = img)
                lbl.image = img
                lbl.grid(row = i, column = 0, padx = 10, pady = 10, sticky = "nw")
        komentar_text = "\n".join(
            [f"@{k['username']}: {k['komentar']}" if isinstance(k, dict) else str(k) for k in komentar]
        )
        tk.Label(output_frame, text = komentar_text, justify = "left", wraplength = 400, anchor = "w")\
            .grid(row = i, column = 1, padx = 10, pady = 10, sticky = "nw")

# GUI
root = tk.Tk()
root.title("Instagram Crawler")
root.geometry("800x600")

tk.Label(root, text = "Pencarian: ").grid(row = 0, column = 0, padx = 10, pady = 20, sticky = "w")

combo = ttk.Combobox(root, values = ["Hashtag", "Profile", "Link"], state = "readonly")
combo.current(0)
combo.grid(row = 0, column = 1, padx = 5)

entry = tk.Entry(root, width = 40)
entry.grid(row = 0, column = 2, padx = 5)

tk.Button(root, text = "Crawl", command = crawl_action).grid(row = 0, column = 3, padx = 5)

canvas = tk.Canvas(root)
scrollbar = ttk.Scrollbar(root, orient = "vertical", command = canvas.yview)
scrollable_frame = ttk.Frame(canvas)

scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion = canvas.bbox("all")))
canvas.create_window((0, 0), window = scrollable_frame, anchor = "nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.grid(row = 1, column = 0, columnspan = 4, sticky = "nsew")
scrollbar.grid(row = 1, column = 4, sticky = "ns")

output_frame = scrollable_frame

root.grid_rowconfigure(1, weight = 1)
root.grid_columnconfigure(2, weight = 1)

# Context Instagram (isi sesuai akun)
ctx = create_context(username = "", session_id = "", csrf_token = "")

root.mainloop()