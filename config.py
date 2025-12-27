import os

# Projenin temel dizinini alıyoruz.
basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    # Gizli anahtar, session ve form güvenliği için kullanılır.
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'cok-gizli-bir-anahtar'
    
    # SQLAlchemy veritabanı URI'si. SQLite veritabanı dosyasının nerede olacağını belirtir.
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, 'veritabani.db')
        
    # SQLAlchemy'nin olay sistemini devre dışı bırakarak performansı artırır.
    SQLALCHEMY_TRACK_MODIFICATIONS = False
