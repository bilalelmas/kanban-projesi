from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

# Veritabanı nesnesini başlatıyoruz. Bu nesne diğer dosyalardan da çağrılacak.
db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'kullanicilar'
    id = db.Column(db.Integer, primary_key=True)
    eposta = db.Column(db.String(120), unique=True, nullable=False)
    sifre_hash = db.Column(db.String(128), nullable=False)
    olusturma_tarihi = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    
    # Bir kullanıcının birden çok projesi olabileceğini belirten ilişki.
    # 'backref' sayesinde bir projeden `.sahip` diyerek kullanıcıya erişebiliriz.
    # 'lazy=True' SQLAlchemy'nin verileri gerektiğinde yüklemesini sağlar.
    projeler = db.relationship('Project', backref='sahip', lazy=True, cascade="all, delete-orphan")

class Project(db.Model):
    __tablename__ = 'projeler'
    id = db.Column(db.Integer, primary_key=True)
    proje_adi = db.Column(db.String(100), nullable=False)
    aciklama = db.Column(db.Text, nullable=True)
    olusturma_tarihi = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    
    # Bu projenin hangi kullanıcıya ait olduğunu belirten Foreign Key.
    # 'kullanicilar.id' ifadesi, 'kullanicilar' tablosundaki 'id' sütununu referans alır.
    kullanici_id = db.Column(db.Integer, db.ForeignKey('kullanicilar.id'), nullable=False)

    # Bir projenin birden çok görevi olabileceğini belirten ilişki.
    gorevler = db.relationship('Task', backref='proje', lazy=True, cascade="all, delete-orphan")

class Task(db.Model):
    __tablename__ = 'gorevler'
    id = db.Column(db.Integer, primary_key=True)
    gorev_basligi = db.Column(db.String(200), nullable=False)
    durum = db.Column(db.String(20), nullable=False, default='Yapılacak') # Örn: Yapılacak, Yapılıyor, Tamamlandı
    olusturma_tarihi = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    # Bu görevin hangi projeye ait olduğunu belirten Foreign Key.
    proje_id = db.Column(db.Integer, db.ForeignKey('projeler.id'), nullable=False)
