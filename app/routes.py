from flask import Blueprint, request, jsonify, current_app, abort
from .models import db, User, Project, Task
from werkzeug.security import generate_password_hash, check_password_hash
import jwt
from datetime import datetime, timedelta, timezone
from .decorators import token_required

api = Blueprint('api', __name__)

def verify_project_owner(project, current_user):
    """Projenin sahibini doğrular, değilse 403 hatası fırlatır."""
    if project.kullanici_id != current_user.id:
        abort(403)

@api.route('/register', methods=['POST'])
def register_user():
    data = request.get_json()
    if not data or not 'eposta' in data or not 'sifre' in data:
        return jsonify({'message': 'Eksik bilgi!'}), 400
    if User.query.filter_by(eposta=data['eposta']).first():
        return jsonify({'message': 'Bu e-posta adresi zaten kullanılıyor!'}), 409
    hashed_sifre = generate_password_hash(data['sifre'], method='pbkdf2:sha256')
    new_user = User(eposta=data['eposta'], sifre_hash=hashed_sifre)
    db.session.add(new_user)
    db.session.commit()
    return jsonify({'message': 'Kullanıcı başarıyla oluşturuldu!'}), 201

@api.route('/login', methods=['POST'])
def login_user():
    data = request.get_json()
    if not data or not 'eposta' in data or not 'sifre' in data:
        return jsonify({'message': 'Eksik bilgi!'}), 400
    user = User.query.filter_by(eposta=data['eposta']).first()
    if not user or not check_password_hash(user.sifre_hash, data['sifre']):
        return jsonify({'message': 'E-posta veya şifre hatalı!'}), 401
    token_payload = {
        'user_id': user.id,
        'exp': datetime.utcnow() + timedelta(hours=24)
    }
    token = jwt.encode(
        token_payload,
        current_app.config['SECRET_KEY'],
        algorithm="HS256"
    )
    return jsonify({'token': token})

@api.route('/dashboard')
@token_required
def dashboard_data(current_user):
    pass
@api.route('/projects', methods=['POST'])
@token_required
def create_project(current_user):
    """Giriş yapmış kullanıcı için yeni bir proje oluşturur."""
    data = request.get_json()
    if not data or not 'proje_adi' in data:
        return jsonify({'message': 'Proje adı gerekli!'}), 400

    new_project = Project(
        proje_adi=data['proje_adi'],
        aciklama=data.get('aciklama', ''),  # Açıklama opsiyonel
        kullanici_id=current_user.id
    )
    db.session.add(new_project)
    db.session.commit()

    # DÜZELTME 1: Eksik olan return ifadesi eklendi.
    return jsonify({'message': 'Proje başarıyla oluşturuldu!', 'project_id': new_project.id}), 201
@api.route('/projects', methods=['GET'])
@token_required
def get_projects(current_user):
    """Giriş yapmış kullanıcının tüm projelerini listeler."""
    projects = Project.query.filter_by(kullanici_id=current_user.id).all()
    
    output = []
    for project in projects:
        project_data = {
            'id': project.id,
            'proje_adi': project.proje_adi,
            'aciklama': project.aciklama,
            'olusturma_tarihi': project.olusturma_tarihi.isoformat()  # Tarihi string'e çevir
        }
        output.append(project_data)

    # DÜZELTME 2: Eksik olan return ifadesi eklendi.
    return jsonify({'projects': output})


# --- YENİ EKLENEN GÖREV ROTALARI ---

@api.route('/projects/<int:project_id>/tasks', methods=['POST'])
@token_required
def create_task(current_user, project_id):
    project = Project.query.get_or_404(project_id)
    verify_project_owner(project, current_user)
    data = request.get_json()
    if not data or not 'gorev_basligi' in data:
        return jsonify({'message': 'Görev başlığı zorunludur!'}), 400
    new_task = Task(
        gorev_basligi=data['gorev_basligi'],
        proje_id=project_id
    )
    db.session.add(new_task)
    db.session.commit()
    return jsonify({'message': 'Görev başarıyla eklendi!'}), 201

@api.route('/projects/<int:project_id>/tasks', methods=['GET'])
@token_required
def get_tasks_for_project(current_user, project_id):
    project = Project.query.get_or_404(project_id)
    verify_project_owner(project, current_user)
    tasks = Task.query.filter_by(proje_id=project_id).all()
    output = []
    for task in tasks:
        task_data = {
            'id': task.id,
            'gorev_basligi': task.gorev_basligi,
            'durum': task.durum,
            'olusturma_tarihi': task.olusturma_tarihi
        }
        output.append(task_data)
    return jsonify({'tasks': output})

@api.route('/tasks/<int:task_id>', methods=['PUT'])
@token_required
def update_task_status(current_user, task_id):
    """Belirli bir görevin durumunu günceller."""
    task = Task.query.get_or_404(task_id)
    
    # DÜZELTME: 'task.project' -> 'task.proje' olarak değiştirildi
    if task.proje.kullanici_id != current_user.id:
        return jsonify({'message': 'Bu işlem için yetkiniz yok!'}), 403

    data = request.get_json()
    new_status = data.get('durum')

    if not new_status or new_status not in ['Yapılacak', 'Yapılıyor', 'Tamamlandı']:
        return jsonify({'message': 'Geçersiz durum bilgisi!'}), 400

    task.durum = new_status
    db.session.commit()

    return jsonify({'message': f'Görev (ID: {task.id}) durumu "{new_status}" olarak güncellendi.'})

@api.route('/tasks/<int:task_id>', methods=['DELETE'])
@token_required
def delete_task(current_user, task_id):
    """Belirli bir görevi siler."""
    task = Task.query.get_or_404(task_id)

    # DÜZELTME: 'task.project' -> 'task.proje' olarak değiştirildi
    if task.proje.kullanici_id != current_user.id:
        return jsonify({'message': 'Bu işlem için yetkiniz yok!'}), 403

    db.session.delete(task)
    db.session.commit()

    return jsonify({'message': 'Görev başarıyla silindi.'})

@api.route('/projects/<int:project_id>', methods=['DELETE'])
@token_required
def delete_project(current_user, project_id):
    """Belirli bir projeyi ve ona bağlı tüm görevleri siler."""
    project = Project.query.get_or_404(project_id)

    if project.kullanici_id != current_user.id:
        return jsonify({'message': 'Bu işlem için yetkiniz yok!'}), 403

    Task.query.filter_by(proje_id=project_id).delete()
    db.session.delete(project)
    db.session.commit()

    return jsonify({'message': 'Proje ve bağlı tüm görevler başarıyla silindi.'})

@api.errorhandler(404)
def resource_not_found(e):
    """404 Not Found hatası için özel JSON cevabı."""
    return jsonify(error=str(e), message="İstenen kaynak bulunamadı."), 404

@api.errorhandler(403)
def forbidden(e):
    """403 Forbidden hatası için özel JSON cevabı."""
    return jsonify(error=str(e), message="Bu işlem için yetkiniz yok."), 403

@api.errorhandler(500)
def internal_server_error(e):
    """500 Internal Server Error hatası için özel JSON cevabı."""
    return jsonify(error=str(e), message="Sunucuda bir hata oluştu."), 500

