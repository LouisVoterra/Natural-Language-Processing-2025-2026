import nltk
import mysql.connector 
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from flask import Flask, render_template, request

app = Flask(__name__) #inisialisasi


nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('averaged_perceptron_tagger_eng') 

from nltk.corpus import wordnet, stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from nltk.tag import pos_tag


mydb = mysql.connector.connect(host="localhost", user="root", password="", database="chatbot")
stop_words = set(stopwords.words('english'))


#=======================[METHOD]==================================

def takeQuestionWord(question):
    question_arr = ['what','where','why','who','when','how']
    comp = ['many','much']
    question_word = ""
    tokens = word_tokenize(question.lower())
    
    for word in tokens:
        if word in (quest for quest in question_arr):
            question_word = word.capitalize()
        
        if question_word == "How":
            if word.lower() in comp:
                question_word += " " + str(word.lower())
                break
        elif question_word != "How" and question_word != "":
            break
    
    return question_word

def keywordExtractor(question):
    lemmatizer = WordNetLemmatizer()
    arr_pos = ['NN','NNS','NNP','NNPS','PRP','PRP$','VB','VBD','VBG','VBN','VBP','VBZ',
               'RB','RBR','RBS']
    question = pos_tag(word_tokenize(question))
    keyword = []
    for word in question:
       
        if word[0] not in stop_words and word[1] in arr_pos:
            keyword.append(lemmatizer.lemmatize(word[0]))
    return keyword

def select(questionWord, keyword):
    array_answer = []
    array_keyword = []
    rows, words = findDB(questionWord, keyword)

    if(len(rows) == 1):
        return rows[0][0]
    else:
        for row in rows:
            array_answer.append(row[0])
            array_keyword.append(row[1])
        return similarity(array_answer, array_keyword, words)
 

def findDB(questionWord, keyword):
    cursor = mydb.cursor()
    words = ""
    for w in keyword:
        words += w + "; "
    
    if words == "":
        words = "; "
    
    
    sql = "SELECT answer, keyword FROM question WHERE question_word = %s AND keyword LIKE %s"
    cursor.execute(sql, (questionWord, '%' + words + '%'))
    rows = cursor.fetchall()
    return (rows, words)

def similarity(array_answer, array_keyword, words):
    idx = i = sim = 0
    for key in array_keyword:
        tfidf = TfidfVectorizer()
        vector = tfidf.fit_transform([words, key])
        cos = cosine_similarity(vector)
        res = cos[0][1]
        if sim < res:
            sim = res
            idx = i
        i += 1
        
    if (sim > 0.5): 
        return array_answer[idx]
    else:
        
        idx = i = sim = 0
        for ans in array_answer:
            tfidf = TfidfVectorizer()
            vector = tfidf.fit_transform([words, ans])
            cos = cosine_similarity(vector)
            res = cos[0][1]
            if sim < res:
                sim = res
                idx = i
            i += 1
        
        if (sim > 0.5): return array_answer[idx]
        else: return "no answer"

def getSynonyms(word):
    
    syn = [] 
    for synset in wordnet.synsets(word):
        for lemma in synset.lemmas():
            if (lemma.name() != word and lemma.name() not in syn):
                syn.append(lemma.name())
    return syn

#=======================[INPUT OUTPUT]==================================

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get")
def get_bot_response():
    # questions = input("Ask me anything: ")

    questions = request.args.get('msg')
    questionWord = takeQuestionWord(questions)
    keyword = keywordExtractor(questions)

    found = False

    final_answer = "no answer"

    print(questionWord)

    if questionWord == "": 
        print("Question sentence format is incorrect")
    else:
        print(keyword, "\n")
        answer = select(questionWord, keyword)
        
        if(answer != "no answer"):
            final_answer = answer
        else:
            found = False
            
            for key in keyword:
                new_keyword = [word for word in keyword if word != key]
                for syn in getSynonyms(key):
                    new_keyword.append(syn)
                    answer = select(questionWord, new_keyword)
                    
                    if(answer != "no answer"):
                        final_answer = answer
                        found = True
                        break
                    
                    
                    new_keyword = new_keyword[:-1] 
            
                if found: break
            if final_answer == "no answer":
                final_answer = "No Answer"
    return str(final_answer)
    
if __name__ == "__main__":
    app.run(debug=True)