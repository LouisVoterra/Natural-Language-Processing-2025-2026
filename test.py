import re
import string

def cari_kata(user_text, pola):
    clean_text = user_text.translate(str.maketrans("", "", string.punctuation))
    split_text = clean_text.split()

    search_list = []
    for text in split_text:
        search_pola = re.search(pola, text)
        if search_pola:
            search_list.append(text)

    return search_list

def hapus_kata(user_text, pola, ganti = ""):
    clean_text = user_text.translate(str.maketrans("", "", string.punctuation))
    return re.sub(pola, ganti, clean_text)

print(cari_kata("Aku minum jus dan makan nanas enak.", r"^m"))
print(hapus_kata("Password123 harus kuat456", r"[0-9]+"))