import tkinter as tk
from tkinter import ttk


#GUI 

root = tk.Tk()
root.title("Aplikasi Regular Expression Sederhana")
root.geometry("500x500")


tk.Label(root, text="Method Search").grid(row=0, column=0, padx=10, pady=20, sticky="w")
combobox_method = ttk.Combobox(root, values=["findall", "search", "sub"], state="readonly")
combobox_method.current(0)
combobox_method.grid(row=0, column=1, padx=5)


#nanti diganti bagian ini, 
tk.Label(root, text="Pattern").grid(row=1, column=0, padx=10, pady=20, sticky="w")
input_text = tk.Text(root, height=1, width=30)
input_text.grid(row=1, column=1, columnspan=4, padx=10, pady=10)

tk.Label(root, text="Input Text").grid(row=2, column=0, padx=10, pady=20, sticky="w")
input_text = tk.Text(root, height=10, width=50)
input_text.grid(row=3, column=0, columnspan=4, padx=10, pady=10)

tk.Button(root, text="Process").grid(row=0, column=3, padx=5)

tk.Label(root, text="Output").grid(row=4, column=0, padx=10, pady=20, sticky="w")
output_text = tk.Text(root, height=10, width=50)



root.mainloop()



#backend nya  langsung tulis sini ae, pake method haruse ok