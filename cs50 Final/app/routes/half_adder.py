from flask import Blueprint, render_template

bp = Blueprint('half_adder', __name__, url_prefix='/half-adder')

@bp.route('/')
def index():
    return render_template('half_adder/index.html')
