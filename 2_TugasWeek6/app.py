import tkinter as tk  # Import modul tkinter untuk GUI
from tkinter import scrolledtext  # Import widget teks yang bisa discroll
import nltk  # Import library NLP NLTK
from nltk.corpus import brown  # Import korpus Brown untuk data training POS Tagger
from nltk.stem import PorterStemmer  # Import stemmer bahasa Inggris
from nltk import word_tokenize  # Import tokenizer untuk memecah teks jadi token

nltk.download('brown')  # Download korpus Brown
nltk.download('universal_tagset')  # Download tagset universal POS
nltk.download('punkt_tab')  # Download tokenizer punkt (untuk pemisah kata)

data_training = brown.tagged_sents(tagset='universal')  # Ambil data Brown yang sudah ditag POS
unigram_tagger = nltk.UnigramTagger(data_training)  # Buat UnigramTagger dengan data Brown

ps = PorterStemmer()  # Inisialisasi stemmer Porter

def process_text(text):  # Definisi fungsi untuk memproses teks input
    if not text.strip():  # Cek kalau input kosong
        return "Please enter some text."  # Kembalikan pesan kalau kosong

    kalimat = text.strip()  # Hapus spasi berlebih di awal dan akhir teks
    tokens = word_tokenize(kalimat)  # Tokenisasi teks menjadi kata per kata

    pos_asli = unigram_tagger.tag(tokens)  # Tag POS untuk teks asli

    tokens_stem = [ps.stem(t.lower()) for t in tokens]  # Lakukan stemming pada setiap token

    pos_stem = unigram_tagger.tag(tokens_stem)  # Tag POS untuk hasil stemming

    hasil_filter = []  # List untuk menampung hasil filtering perbandingan POS
    for (asal, pos_a), (stem, pos_s) in zip(pos_asli, pos_stem):  # Iterasi dua list hasil POS
        if pos_a != pos_s and pos_s is not None:  # Kalau POS berubah tapi hasil stem valid
            hasil_filter.append((asal, pos_a))  # Simpan kata asli dengan POS aslinya
        else:  # Kalau POS sama atau POS hasil stem None
            hasil_filter.append((asal if pos_s is None else stem,  # Pilih token sesuai kondisi
                                 pos_a if pos_s is None else pos_s))  # Pilih tag POS sesuai kondisi

    result = []  # List untuk menampung hasil akhir berupa teks deskriptif
    result.append(f"Teks Original : {kalimat}")  # Tambahkan teks asli
    result.append(f"Teks Original dengan POS : {pos_asli}")  # Tambahkan hasil POS teks asli
    result.append(f"Teks Hasil Stemming dengan POS : {pos_stem}")  # Tambahkan hasil POS stemming
    result.append(f"Teks Hasil Filter dengan POS : {hasil_filter}")  # Tambahkan hasil filtering
    return "\n".join(result)  # Gabungkan semua hasil menjadi satu string dengan newline

root = tk.Tk()  # Inisialisasi jendela utama tkinter
root.title("Aplikasi Stemming dalam Bahasa Inggris Sederhana")  # Set judul jendela
root.geometry("700x500")  # Atur ukuran jendela aplikasi

tk.Label(root, text="Input Text").grid(row=0, column=0, padx=10, pady=20, sticky="w")  # Label input teks
input_text = tk.Text(root, height=1, width=40)  # Widget input teks
input_text.grid(row=0, column=1, columnspan=2, padx=10, pady=10)  # Tempatkan input teks di grid

output_box = scrolledtext.ScrolledText(root, width=80, height=20)  # Kotak output scrollable
output_box.grid(row=2, column=0, columnspan=4, padx=10, pady=10)  # Tempatkan output box di grid

def process():  # Fungsi untuk tombol "Process"
    text = input_text.get("1.0", tk.END).strip()  # Ambil teks dari input
    hasil = process_text(text)  # Proses teks dengan fungsi sebelumnya
    output_box.delete("1.0", tk.END)  # Hapus isi output sebelumnya
    output_box.insert(tk.END, hasil + "\n")  # Tampilkan hasil baru di output box

tk.Button(root, text="Process", command=process).grid(row=0, column=3, padx=10)  # Tombol untuk menjalankan proses

root.mainloop()  # Jalankan loop utama aplikasi tkinter