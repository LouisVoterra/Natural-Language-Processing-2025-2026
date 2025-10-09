import tkinter as tk
from tkinter import scrolledtext
import nltk
from nltk.corpus import brown
from nltk.stem import PorterStemmer
from nltk import word_tokenize
nltk.download('brown')
nltk.download('universal_tagset')
nltk.download('punkt_tab')

# === Training Unigram Tagger dengan Brown Corpus ===
data_training = brown.tagged_sents(tagset='universal')
unigram_tagger = nltk.UnigramTagger(data_training)

# === Porter Stemmer ===
ps = PorterStemmer()


# === FUNGSI PROSES TEXT ===
def process_text(text):
    if not text.strip():
        return "Please enter some text."

    # Teks original
    kalimat = text.strip()
    tokens = word_tokenize(kalimat)

    # POS tag sebelum stemming
    pos_asli = unigram_tagger.tag(tokens)

    # Stemming
    tokens_stem = [ps.stem(t.lower()) for t in tokens]

    # POS tag sesudah stemming
    pos_stem = unigram_tagger.tag(tokens_stem)

    # Filter kata jika POS berubah
    hasil_filter = []
    for (asal, pos_a), (stem, pos_s) in zip(pos_asli, pos_stem):
        if pos_a != pos_s and pos_s is not None:
            hasil_filter.append((asal, pos_a))
        else:
            hasil_filter.append((asal if pos_s is None else stem,
                                 pos_a if pos_s is None else pos_s))

    # Gabungkan hasil ke format string
    result = []
    result.append(f"Teks Original : {kalimat}")
    result.append(f"Teks Original dengan POS : {pos_asli}")
    result.append(f"Teks Hasil Stemming dengan POS : {pos_stem}")
    result.append(f"Teks Hasil Filter dengan POS : {hasil_filter}")
    return "\n".join(result)


# === GUI ===
root = tk.Tk()
root.title("Aplikasi Stemming dalam Bahasa Inggris Sederhana")
root.geometry("700x500")

tk.Label(root, text="Input Text").grid(row=0, column=0, padx=10, pady=20, sticky="w")
input_text = tk.Text(root, height=1, width=40)
input_text.grid(row=0, column=1, columnspan=2, padx=10, pady=10)

output_box = scrolledtext.ScrolledText(root, width=80, height=20)
output_box.grid(row=2, column=0, columnspan=4, padx=10, pady=10)


def process():
    text = input_text.get("1.0", tk.END).strip()
    hasil = process_text(text)
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, hasil + "\n")


tk.Button(root, text="Process", command=process).grid(row=0, column=3, padx=10)

root.mainloop()
