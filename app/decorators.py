from functools import wraps
from flask import request, jsonify, current_app
import jwt
from .models import User

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        # İstek başlıklarında 'Authorization' anahtarı var mı diye kontrol et
        if 'Authorization' in request.headers:
            # Bearer'dan sonraki token'ı al
            token = request.headers['Authorization'].split(" ")[1]

        if not token:
            return jsonify({'message': 'Token eksik!'}), 401

        try:
            # Token'ı gizli anahtar ile doğrula
            data = jwt.decode(token, current_app.config['SECRET_KEY'], algorithms=["HS256"])
            # Token içindeki user_id ile veritabanından kullanıcıyı bul
            current_user = User.query.get(data['user_id'])
        except jwt.ExpiredSignatureError:
            return jsonify({'message': 'Token süresi dolmuş!'}), 401
        except Exception as e:
            return jsonify({'message': 'Token geçersiz!'}), 401
        
        # Orijinal route fonksiyonunu, bulunan kullanıcı bilgisiyle birlikte çağır
        return f(current_user, *args, **kwargs)

    return decorated
