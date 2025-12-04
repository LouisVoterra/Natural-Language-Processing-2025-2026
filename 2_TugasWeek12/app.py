import nltk
import numpy as np

from Sastrawi.StopWordRemover.StopWordRemoverFactory import StopWordRemoverFactory
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


from flask import Flask, render_template, request

app = Flask(__name__)

# title = "Kali Brantas Meluap, 2 Desa Terendam Banjir Hampir 3 Meter"
# ori_text = '''Peristiwa banjir bandang akhirnya terjadi lagi. 

#             Banjir kali ini menimpa beberapa desa di daerah sekitar kali Brantas. 

#             Banjir bandang tersebut diduga disebabkan karena intensitas hujan yang turun deras mulai jam 20.00 WIB hingga 06.00 WIB. 

#             Setidaknya sudah 2 desa yang terendam akibat kejadian ini.

#             Diperkirakan karena kejadian ini ada sekitar 165 kepala keluarga terpaksa kehilangan tempat tinggalnya. 

#             Pemerintah juga sudah tanggap dengan memberikan bantuan yang diperlukan.

#             Menurut catatan, sebelumnya juga pernah terjadi banjir di wilayah ini tepatnya sekitar 3 tahun yang lalu. 

#             Namun diperkirakan, banjir bandang kali ini jauh lebih besar daripada tahun sebelumnya. 

#             Dugaan sementara, kejadian ini akibat dari masyarakat kali Brantas sendiri yang membuang sampah sembarangan di sekitaran kali Brantas.'''


def process_summarization(title,ori_text):
    if not ori_text:
        return ""
    
    # Preprocessing
    # Split text to sentence
    sent_list = nltk.tokenize.sent_tokenize(ori_text)
    sent_list.append(title)

    # Stopword and Stemming
    stop_factory = StopWordRemoverFactory()
    stopword = stop_factory.create_stop_word_remover()
    stem_factory = StemmerFactory()
    stemmer = stem_factory.create_stemmer()

    stop_clean = [stopword.remove(sent) for sent in sent_list]
    clean_data = [stemmer.stem(sent) for sent in stop_clean]

    # Feature Extraction (TF-IDF)
    tvec = TfidfVectorizer()
    text_transform = tvec.fit_transform(clean_data)


    # Title Method
    title_result = []
    for i in range(len(clean_data)-1):
        title_result.append(cosine_similarity(text_transform[i], text_transform[len(clean_data)-1]))

    # Location Method
    location_result = []
    for i in range(len(clean_data)-1):
        location_result.append(1 - (i / (len(clean_data)-1)))

    # Frequency Method
    frequency_result = []
    for i in range(len(clean_data)-1):
        frequency_result.append(np.sum(text_transform[i].toarray()))


    # Aggregation Method (BAGIAN YANG DIPERBAIKI STRUKTURNYA)
    aggregation_result = []
    for i in range(len(clean_data)-1):
        temp_result = 0.0
        # Loop j harus masuk (inden) ke dalam loop i
        for j in range(len(clean_data)-1):
            if(i == j):
                continue
            else:
                temp_result += cosine_similarity(text_transform[i], text_transform[j])
        
        # Append harus sejajar dengan for j (di dalam for i)
        aggregation_result.append(temp_result)


    # Combining All Methods
    combine_result = []
    for i in range(len(clean_data)-1):
        # Logika tetap sama, hanya memastikan akses array benar
        val = title_result[i][0][0] + location_result[i] + frequency_result[i] * aggregation_result[i][0][0]
        combine_result.append(val)
        
    # print("Similarity Combination :", combine_result)

    s = np.array(combine_result)
    sort_index = np.flip(np.argsort(s)) # Urutkan dari nilai tertinggi

    # Ambil 30% dari jumlah kalimat
    compression = round(len(clean_data) * 0.3)
    if compression < 1: compression = 1 # Minimal 1 kalimat
    
    # Ambil index terbaik
    top_indexes = sort_index[:compression]
    
    # Urutkan kembali index agar kalimat tampil urut sesuai teks asli
    sum_index = np.sort(top_indexes)

    # Susun hasil ringkasan
    final_summary = []
    for i in sum_index:
        final_summary.append(sent_list[i])

    return " ".join(final_summary)

    # print("=======================Original Text===============")
    # print("Title :", title)
    # print("Text :", ori_text)
    # print("\nSummary Index :", sum_index)
    # print("\n===============Summary Result=============")
    # for i in sum_index:
    #     print(sent_list[i])


@app.route('/', methods=['GET', 'POST'])
def index():
    summary_result = ""
    title_input = ""
    text_input = ""

    if request.method == 'POST':
        title_input = request.form.get('input_title')
        text_input = request.form.get('input_text')
        file = request.files.get('input_file')

        
        if file and file.filename != '':
            try:
                
                if file.filename.endswith('.txt'):
                    text_input = file.read().decode('utf-8')
                
            except Exception as e:
                print(f"Error reading file: {e}")

        
        if text_input and title_input:
            summary_result = process_summarization(title_input, text_input)
        elif text_input and not title_input:
           
            temp_sentences = nltk.sent_tokenize(text_input)
            temp_title = temp_sentences[0] if temp_sentences else "No Title"
            summary_result = process_summarization(temp_title, text_input)

    return render_template('index.html', 
                           summary_result=summary_result,
                           title_input=title_input,
                           text_input=text_input)

if __name__ == '__main__':
    app.run(debug=True)

