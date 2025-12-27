from flask import Blueprint, render_template

bp = Blueprint('learn', __name__, url_prefix='/learn')

@bp.route('/binary')
def binary():
    return render_template('learn/binary.html')

@bp.route('/logic-gates')
def logic_gates():
    return render_template('learn/logic_gates.html')

@bp.route('/practice')
def practice():
    return render_template('learn/practice.html')
