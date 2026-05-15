from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import random
import re
from docx import Document

app = Flask(__name__, static_folder='static')
CORS(app)

UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ---------------- FILE READER ---------------- #

def read_file(filepath):

    text = ""

    # TXT FILE
    if filepath.endswith('.txt'):

        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                text = f.read()

        except:
            with open(filepath, 'r', encoding='latin-1') as f:
                text = f.read()

    # DOCX FILE
    elif filepath.endswith('.docx'):

        doc = Document(filepath)

        for para in doc.paragraphs:
            text += para.text + " "

    return text


# ---------------- GENERATE OPTIONS ---------------- #

def generate_options(correct_answer, all_words):

    options = set()

    # remove special chars
    clean_words = []

    for word in all_words:

        word = re.sub(r'[^a-zA-Z]', '', word)

        if len(word) > 3:
            clean_words.append(word)

    random.shuffle(clean_words)

    options.add(correct_answer)

    for word in clean_words:

        if word.lower() != correct_answer.lower():
            options.add(word)

        if len(options) == 4:
            break

    options = list(options)
    random.shuffle(options)

    return options


# ---------------- GENERATE QUIZ ---------------- #

def generate_quiz(text, num_questions=5):

    text = text.replace('\n', ' ')

    sentences = text.split('.')

    random.shuffle(sentences)

    quiz = []

    all_words = text.split()

    for sentence in sentences:

        sentence = sentence.strip()

        if len(quiz) >= num_questions:
            break

        words = sentence.split()

        if len(words) < 7:
            continue

        # Choose meaningful words
        filtered_words = [
            word for word in words
            if len(word) > 4 and word.isalpha()
        ]

        if not filtered_words:
            continue

        answer = random.choice(filtered_words)

        question = sentence.replace(answer, "_____ ", 1)

        options = generate_options(answer, all_words)

        quiz.append({
            "question": question,
            "options": options,
            "answer": answer
        })

    return quiz


# ---------------- HOME ROUTE ---------------- #

@app.route('/')
def home():
    return send_from_directory('static', 'index.html')


# ---------------- QUIZ API ---------------- #

@app.route('/generate-quiz', methods=['POST'])
def create_quiz():

    try:

        text = ''

        num_questions = int(
            request.form.get('num_questions', 5)
        )

        # Textarea content
        if 'text' in request.form:
            text += request.form['text']

        # Uploaded file
        if 'file' in request.files:

            file = request.files['file']

            if file.filename != '':

                filepath = os.path.join(
                    UPLOAD_FOLDER,
                    file.filename
                )

                file.save(filepath)

                file_text = read_file(filepath)

                text += " " + file_text

        if not text.strip():

            return jsonify({
                'error': 'No text provided'
            })

        quiz = generate_quiz(text, num_questions)

        return jsonify(quiz)

    except Exception as e:

        return jsonify({
            'error': str(e)
        })


# ---------------- RUN APP ---------------- #

if __name__ == '__main__':
    app.run(debug=True)