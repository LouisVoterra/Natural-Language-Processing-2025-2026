from flask import Flask, render_template, request
from apyori import apriori
from Sastrawi.StopWordRemover.StopWordRemoverFactory import StopWordRemoverFactory
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

stop_factory = StopWordRemoverFactory()
stopword = stop_factory.create_stop_word_remover()
stem_factory = StemmerFactory()
stemmer = stem_factory.create_stemmer()

def process_nlp(answer_keys, student_answer, max_score):
    all_texts = answer_keys + [student_answer]
    clean_data = []
    
    for text in all_texts:
        if not text.strip():
            continue
        clean_stop = stopword.remove(text)
        clean_stem = stemmer.stem(clean_stop)
        clean_data.append(clean_stem)
    
    if not clean_data:
        return 0

    clean_keys = clean_data[:-1]
    clean_student_ans = clean_data[-1]
    
    token_keys = [sent.split() for sent in clean_keys]
    token_student = clean_student_ans.split()

    association_rules = apriori(token_keys, min_confidence = 0.5, min_support = 0.5)
    rule_results = list(association_rules)
    
    apriori_pass = False
    
    correct_rules_count = 0
    total_valid_rules = 0

    if rule_results:
        for item in rule_results:
            item_base = [x for x in item[2][0][0]]
            item_add = [y for y in item[2][0][1]]
            
            base_match = all(x in token_student for x in item_base)
            
            if base_match:
                add_match = all(y in token_student for y in item_add)
                if add_match:
                    correct_rules_count += 1
            
            total_valid_rules += 1

        if total_valid_rules > 0 and correct_rules_count >= (len(rule_results) // 2):
            apriori_pass = True
    
    final_score = 0
    
    if apriori_pass:
        final_score = float(max_score)
    else:
        if not clean_keys:
             return 0
             
        tvec = TfidfVectorizer()
        combined_for_tfidf = clean_keys + [clean_student_ans]
        tfidf_matrix = tvec.fit_transform(combined_for_tfidf)
        
        student_vec = tfidf_matrix[-1]
        max_sim = 0
        
        for i in range(len(clean_keys)):
            sim = cosine_similarity(tfidf_matrix[i], student_vec)[0][0]
            if sim > max_sim:
                max_sim = sim
        
        final_score = max_sim * float(max_score)

    return round(final_score, 5)

@app.route('/', methods = ['GET', 'POST'])
def index():
    result_score = ''
    input_keys = ''
    input_student = ''
    input_max = '10'

    if request.method == 'POST':
        try:
            max_point = request.form.get('maxPoint', 10)
            
            uploaded_file = request.files.get('fileInput')
            
            keys_list = []
            student_ans = ''

            if uploaded_file and uploaded_file.filename != '':
                content = uploaded_file.read().decode('utf-8').replace('\r\n', '\n')
                
                parts = content.split('\n\n')
                
                if len(parts) >= 2:
                    raw_keys = parts[0].strip().split('\n')
                    keys_list = [k.strip() for k in raw_keys if k.strip()]
                    
                    student_ans = parts[1].strip().replace('\n', ' ')
                else:
                    result_score = 'Error: Tambahkan 1 baris kosong untuk memisahkan daftar kunci jawaban dan jawaban siswa.'
            
            else:
                raw_keys_input = request.form.get('answerKeys', '')
                keys_list = [k.strip() for k in raw_keys_input.split('\n') if k.strip()]
                student_ans = request.form.get('studentAnswer', '')

            if keys_list and student_ans:
                score = process_nlp(keys_list, student_ans, max_point)
                result_score = f'{score}'
            else:
                if not result_score:
                    result_score = 'Mohon isi data dengan lengkap.'

        except Exception as e:
            result_score = f'Error: {str(e)}'

    return render_template('index.html', result = result_score)

if __name__ == '__main__':
    app.run(debug = True, port = 5001)