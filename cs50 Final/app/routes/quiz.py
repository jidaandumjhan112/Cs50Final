from flask import Blueprint, render_template, request, redirect, url_for
from app import get_db
import random

bp = Blueprint('quiz', __name__, url_prefix='/quiz')

QUESTIONS = [
    {
        'id': 1,
        'question': 'What is the binary representation of "OFF"?',
        'options': ['0', '1', '10', 'NULL'],
        'answer': '0'
    },
    {
        'id': 2,
        'question': 'Which gate outputs 1 only if BOTH inputs are 1?',
        'options': ['OR', 'XOR', 'AND', 'NOT'],
        'answer': 'AND'
    },
    {
        'id': 3,
        'question': 'What does a Half Adder compute?',
        'options': ['Multiplication', 'Single-bit Addition', 'Subtraction', 'Division'],
        'answer': 'Single-bit Addition'
    },
    {
        'id': 4,
        'question': 'In a Half Adder, the Sum bit is calculated using which gate?',
        'options': ['AND', 'OR', 'XOR', 'NOT'],
        'answer': 'XOR'
    },
    {
        'id': 5,
        'question': 'If Input A=1 and Input B=1, what is the output of an OR gate?',
        'options': ['0', '1'],
        'answer': '1'
    },
    {
        'id': 6,
        'question': 'What is NOT 1?',
        'options': ['0', '1', '10', '-1'],
        'answer': '0'
    },
    {
        'id': 7,
        'question': 'Which gate outputs 1 if inputs are DIFFERENT?',
        'options': ['AND', 'OR', 'XOR', 'NAND'],
        'answer': 'XOR'
    },
    {
        'id': 8,
        'question': 'In binary, what is 1 + 0?',
        'options': ['0', '1', '10', '11'],
        'answer': '1'
    },
    {
        'id': 9,
        'question': 'In a Half Adder, the Carry bit is calculated using which gate?',
        'options': ['OR', 'AND', 'XOR', 'NOT'],
        'answer': 'AND'
    },
    {
        'id': 10,
        'question': 'How many inputs does a NOT gate have?',
        'options': ['1', '2', '3', '0'],
        'answer': '1'
    },
    {
        'id': 11,
        'question': 'What is the decimal value of binary 10?',
        'options': ['1', '2', '3', '10'],
        'answer': '2'
    },
    {
        'id': 12,
        'question': 'If A=0 and B=1, what is A AND B?',
        'options': ['0', '1'],
        'answer': '0'
    }
]

@bp.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        score = 0
        questions_answered = 0
        time_taken = int(request.form.get('time_taken', 0))

        # Grade the answers
        for q in QUESTIONS:
            key = f'q{q["id"]}'
            if key in request.form:
                questions_answered += 1
                user_answer = request.form.get(key)
                if user_answer == q['answer']:
                    score += 1
        
        # Calculate percentage based on answered questions (should be 5)
        # Avoid division by zero if something goes wrong
        total = questions_answered if questions_answered > 0 else 5
        percent = int((score / total) * 100)

        # Save to DB (User ID 1 default)
        db = get_db()
        db.execute(
            'INSERT INTO quiz_history (user_id, score, time_taken) VALUES (?, ?, ?)',
            (1, percent, time_taken)
        )
        db.commit()

        # We need to re-fetch the questions that were just answered to show results
        # Or better yet, just show the score. The template shows "Quiz Complete".
        # We pass 'questions' just in case, but strict randomization makes "reviewing" harder 
        # unless we pass the specific IDs back. For now, matching existing flow.
        return render_template('quiz/index.html', result=True, score=percent, total_questions=total)

    # GET request: Select 5 random questions
    current_questions = random.sample(QUESTIONS, 5)
    return render_template('quiz/index.html', questions=current_questions, result=False)
