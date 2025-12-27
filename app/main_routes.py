from flask import Blueprint, render_template

main = Blueprint('main', __name__)

@main.route('/')
def index():
    return render_template('index.html')

@main.route('/login')
def login():
    return render_template('login.html')

@main.route('/register')
def register():
    return render_template('register.html')

@main.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

# --- YENİ EKLENEN ROTA ---
@main.route('/project/<int:project_id>')
def project_detail(project_id):
    """Belirli bir projenin detay sayfasını sunar."""
    # project_id'yi şablona gönderiyoruz ki JavaScript kullanabilsin.
    return render_template('project_detail.html', project_id=project_id)

