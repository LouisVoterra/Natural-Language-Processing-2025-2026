from flask import Flask, render_template, request



app = Flask(__name__)


def input_answer(text_input=None):
    if request.method == 'POST':
        text_input = request.form.get('answerKeys')
        return text_input
def input_student_answer(text_input=None):
    if request.method == 'POST':
        text_input = request.form.get('studentAnswer')
        return text_input

@app.route('/', methods=['GET', 'POST'])
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, port=5001)