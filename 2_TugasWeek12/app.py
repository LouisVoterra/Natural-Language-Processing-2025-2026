import nltk
import numpy as np
import docx  # <-- untuk membaca file .docx

from Sastrawi.StopWordRemover.StopWordRemoverFactory import StopWordRemoverFactory
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from flask import Flask, render_template, request

app = Flask(__name__)

def read_docx(file):
    """Membaca isi file DOCX"""
    document = docx.Document(file)
    full_text = "\n".join([para.text for para in document.paragraphs])
    return full_text


def process_summarization(title, ori_text):
    if not ori_text:
        return ""
    
    # Preprocessing
    sent_list = nltk.tokenize.sent_tokenize(ori_text)
    sent_list.append(title)

    # Stopword & Stemming
    stop_factory = StopWordRemoverFactory()
    stopword = stop_factory.create_stop_word_remover()
    stem_factory = StemmerFactory()
    stemmer = stem_factory.create_stemmer()

    stop_clean = [stopword.remove(sent) for sent in sent_list]
    clean_data = [stemmer.stem(sent) for sent in stop_clean]

    # TF-IDF
    tvec = TfidfVectorizer()
    text_transform = tvec.fit_transform(clean_data)

    # Title Method
    title_result = [
        cosine_similarity(text_transform[i], text_transform[-1])
        for i in range(len(clean_data)-1)
    ]

    # Location Method
    location_result = [
        1 - (i / (len(clean_data)-1))
        for i in range(len(clean_data)-1)
    ]

    # Frequency Method
    frequency_result = [
        np.sum(text_transform[i].toarray())
        for i in range(len(clean_data)-1)
    ]

    # Aggregation Method
    aggregation_result = []
    for i in range(len(clean_data)-1):
        temp_result = 0.0
        for j in range(len(clean_data)-1):
            if i != j:
                temp_result += cosine_similarity(text_transform[i], text_transform[j])
        aggregation_result.append(temp_result)

    # Combine
    combine_result = []
    for i in range(len(clean_data)-1):
        val = (
            title_result[i][0][0]
            + location_result[i]
            + frequency_result[i] * aggregation_result[i][0][0]
        )
        combine_result.append(val)

    s = np.array(combine_result)
    sort_index = np.flip(np.argsort(s))

    compression = round(len(clean_data) * 0.3)
    if compression < 1:
        compression = 1

    top_indexes = sort_index[:compression]
    sum_index = np.sort(top_indexes)

    final_summary = [sent_list[i] for i in sum_index]
    return " ".join(final_summary)


@app.route('/', methods=['GET', 'POST'])
def index():
    summary_result = ""
    title_input = ""
    text_input = ""

    if request.method == 'POST':
        title_input = request.form.get('input_title')
        text_input = request.form.get('input_text')
        file = request.files.get('input_file')

        # Jika upload file
        if file and file.filename != '':
            try:
                filename = file.filename.lower()

                if filename.endswith('.txt'):
                    text = file.read().decode('utf-8').strip()

                elif filename.endswith('.docx'):
                    text = read_docx(file).strip()

                else:
                    text = ""

                # Pisahkan original text dan title
                parts = text.strip().split("\n")
                parts = [p.strip() for p in parts if p.strip()]

                if len(parts) >= 2:
                    text_input = " ".join(parts[:-1])  # semua kecuali baris terakhir
                    title_input = parts[-1]            # baris terakhir = title

            except Exception as e:
                print(f"Error reading file: {e}")

        # Jika input manual
        if text_input and title_input:
            summary_result = process_summarization(title_input, text_input)

    return render_template(
        'index.html',
        summary_result=summary_result,
        title_input=title_input,
        text_input=text_input
    )


if __name__ == '__main__':
    app.run(debug=True)
