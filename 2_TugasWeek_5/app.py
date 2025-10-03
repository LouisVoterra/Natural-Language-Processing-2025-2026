import tkinter as tk
from tkinter import ttk
import re

#backend nya  langsung tulis sini ae, pake method haruse ok

def regular_expression():
    method = combobox_method.get()
    pattern = pattern_text.get("1.0", tk.END).strip()
    input_str = input_text.get("1.0", tk.END).strip()

    output_text.delete("1.0", tk.END)

    if method == "search":
        match = re.search(pattern, input_str)
        if match:
                output_text.insert(tk.END, f"Match found: {match.group()}\n")
        else:
            output_text.insert(tk.END, "No match found\n")
    elif method == "sub":
        result = re.sub(pattern, "REPLACED", input_str)
        output_text.insert(tk.END, f"Result after substitution:\n{result}\n")
    else:
        output_text.insert(tk.END, "Invalid method selected\n")




# GUI
root = tk.Tk()
root.title("Aplikasi Regular Expression Sederhana")
root.geometry("500x500")

tk.Label(root, text="Method").grid(row=0, column=0, padx=10, pady=20, sticky="w")
combobox_method = ttk.Combobox(root, values=["search", "sub"], state="readonly")
combobox_method.current(0)
combobox_method.grid(row=0, column=1, padx=5)

tk.Label(root, text="Pattern").grid(row=1, column=0, padx=10, pady=20, sticky="w")
pattern_text = tk.Text(root, height=1, width=30)
pattern_text.grid(row=1, column=1, columnspan=4, padx=10, pady=10)

tk.Label(root, text="Input Text").grid(row=2, column=0, padx=10, pady=20, sticky="w")
input_text = tk.Text(root, height=10, width=50)
input_text.grid(row=3, column=0, columnspan=4, padx=10, pady=10)

tk.Button(root, text="Process", command=regular_expression).grid(row=0, column=3, padx=5)

tk.Label(root, text="Output").grid(row=4, column=0, padx=10, pady=20, sticky="w")
output_text = tk.Text(root, height=5, width=50, relief="solid")
output_text.grid(row=5, column=1, padx=10, pady=10)

root.mainloop()
