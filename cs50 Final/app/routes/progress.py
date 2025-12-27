from flask import Blueprint, render_template
from app import get_db

bp = Blueprint('progress', __name__, url_prefix='/progress')

@bp.route('/')
def index():
    db = get_db()
    
    # Get Stats
    stats = db.execute('''
        SELECT 
            COUNT(id) as total_quizzes,
            AVG(score) as avg_score,
            MAX(score) as best_score,
            AVG(time_taken) as avg_time
        FROM quiz_history
        WHERE user_id = 1
    ''').fetchone()

    # Get Recent History
    history = db.execute('''
        SELECT score, time_taken, timestamp 
        FROM quiz_history 
        WHERE user_id = 1 
        ORDER BY timestamp DESC 
        LIMIT 10
    ''').fetchall()

    return render_template('progress/index.html', stats=stats, history=history)
