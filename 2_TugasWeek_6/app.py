import tkinter as tk
from tkinter import ttk, scrolledtext
import nltk
from nltk.corpus import brown 
from nltk.stem import PorterStemmer

def process_text(text):

    original_pos = ""
    stemmed_pos = ""
    filtered_tokens = ""

    result = []
    result.append(f"Teks Original : {text}")
    result.append(f"Teks Original dengan POS : {original_pos}")
    result.append(f"Teks Hasil Stemming dengan POS : {stemmed_pos}")
    result.append(f"Teks Hasil Filter dengan POS : {filtered_tokens}")
    return "\n".join(result)



#GUI

root = tk.Tk()
root.title("Aplikasi Stemming dalam Bahasa Inggris Sederhana")
root.geometry("500x500")

tk.Label(root, text="Input Text").grid(row=0, column=0, padx=10, pady=20, sticky="w")
input_text = tk.Text(root, height=1, width=30)
input_text.grid(row=0, column=1, columnspan=1, padx=10, pady=10)

output_box = scrolledtext.ScrolledText(root, width=80, height=20)
output_box.grid(row=2, column=0, columnspan=3, padx=10, pady=10)

def process():
    text = input_text.get("1.0", tk.END).strip()
    if text.strip() == "":
        output_box.insert(tk.END, "Please enter some text.\n")
        return
    hasil = process_text(text)
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, hasil + "\n")

tk.Button(root, text="Process", command=process).grid(row=0, column=3, padx=5)


root.mainloop()