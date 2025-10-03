# Import Libraries
import tkinter as tk
from tkinter import ttk
import re
import string

# Logic
def cari_kata(user_text, pola):
    clean_text = user_text.translate(str.maketrans("", "", string.punctuation))
    split_text = clean_text.split()

    search_list = []
    for text in split_text:
        search_pola = re.search(pola, text)
        if search_pola:
            search_list.append(text)

    return search_list

def hapus_kata(user_text, pola, ganti=""):
    clean_text = user_text.translate(str.maketrans("", "", string.punctuation))
    return re.sub(pola, ganti, clean_text)

def regular_expression():
    method = combobox_method.get()
    pattern = pattern_text.get("1.0", tk.END).strip()
    input_str = input_text.get("1.0", tk.END).strip()
    replacement = replacement_text.get("1.0", tk.END).strip() if method == "hapus" else ""

    output_text.delete("1.0", tk.END)

    if method == "cari":
        result = cari_kata(input_str, pattern)
        if result:
            output_text.insert(tk.END, f"Kata yang cocok: {', '.join(result)}\n")
        else:
            output_text.insert(tk.END, "Tidak ada kata yang cocok\n")

    elif method == "hapus":
        result = hapus_kata(input_str, pattern, replacement if replacement else "")
        output_text.insert(tk.END, f"Hasil setelah hapus/ganti:\n{result}\n")

def on_method_change(event):
    method = combobox_method.get()
    if method == "hapus":
        replacement_label.grid(row=2, column=0, padx=10, pady=20, sticky="w")
        replacement_text.grid(row=2, column=1, columnspan=4, padx=10, pady=10)
    else:
        replacement_label.grid_remove()
        replacement_text.grid_remove()

def on_pattern_change(event = None):
    pattern = pattern_text.get("1.0", tk.END).strip()
    if pattern:
        process_button.config(state="normal")
    else:
        process_button.config(state="disabled")

# GUI
root = tk.Tk()
root.title("Aplikasi Regular Expression Sederhana")
root.geometry("650x650")

tk.Label(root, text="Method").grid(row=0, column=0, padx=10, pady=20, sticky="w")
combobox_method = ttk.Combobox(root, values=["cari", "hapus"], state="readonly")
combobox_method.current(0)
combobox_method.grid(row=0, column=1, padx=5)
combobox_method.bind("<<ComboboxSelected>>", on_method_change)

tk.Label(root, text="Pattern").grid(row=1, column=0, padx=10, pady=20, sticky="w")
pattern_text = tk.Text(root, height=1, width=30)
pattern_text.grid(row=1, column=1, columnspan=4, padx=10, pady=10)
pattern_text.bind("<KeyRelease>", on_pattern_change)

replacement_label = tk.Label(root, text="Replacement (optional)")
replacement_text = tk.Text(root, height=1, width=30)
replacement_label.grid_remove()
replacement_text.grid_remove()

tk.Label(root, text="Input Text").grid(row=3, column=0, padx=10, pady=20, sticky="w")
input_text = tk.Text(root, height=10, width=50)
input_text.grid(row=4, column=0, columnspan=4, padx=10, pady=10)

process_button = tk.Button(root, text="Process", command=regular_expression, state="disabled")
process_button.grid(row=0, column=3, padx=5)

tk.Label(root, text="Output").grid(row=5, column=0, padx=10, pady=20, sticky="w")
output_text = tk.Text(root, height=5, width=50, relief="solid")
output_text.grid(row=6, column=1, padx=10, pady=10)

root.mainloop()