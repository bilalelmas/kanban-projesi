# Kanban Tarzı Görev Yönetim Panosu

Bu proje, kullanıcıların projelerini ve bu projelere ait görevleri yönetebileceği, modern ve interaktif bir web uygulamasıdır. Kullanıcılar görevlerini "Yapılacak", "Yapılıyor" ve "Tamamlandı" gibi sütunlar arasında sürükleyip bırakarak durumlarını güncelleyebilirler.

Bu uygulama, 20 günlük bir yazılım geliştirme stajı kapsamında geliştirilmiştir.

## ✨ Temel Özellikler
- **Kullanıcı Yönetimi**: Güvenli kayıt (Register) ve giriş (Login) sistemi.
- **Yetkilendirme**: JWT (JSON Web Token) tabanlı yetkilendirme ile korunan API rotaları.
- **Proje Yönetimi**: Kullanıcıya özel proje oluşturma, listeleme ve silme.
- **Görev Yönetimi**: Projelere özel görevler ekleme, listeleme, silme.
- **İnteraktif Kanban Panosu**: Görevlerin durumlarını sürükle-bırak ile sezgisel bir şekilde güncelleme.
- **Dinamik Arayüz**: API'den gelen verilerle anlık olarak güncellenen, modern bir kullanıcı deneyimi.

## 🛠️ Kullanılan Teknolojiler (Tech Stack)
### Backend
- Python 3
- Flask (Web Framework)
- Flask-SQLAlchemy (ORM)

### Veritabanı
- SQLite (Geliştirme için)

### Frontend
- HTML5
- CSS3
- Bootstrap 5 (CSS Framework)
- JavaScript (ES6+)
- SortableJS (Sürükle-Bırak Kütüphanesi)

### API Test
- Postman

## 🚀 Kurulum ve Çalıştırma
Projeyi yerel makinenizde çalıştırmak için aşağıdaki adımları izleyin.

### 1) Projeyi Klonlayın
```bash
git clone https://github.com/kullanici-adiniz/kanban-projesi.git
cd kanban-projesi
```

### 2) Sanal Ortam (Virtual Environment) Oluşturun ve Aktive Edin
```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3) Gerekli Kütüphaneleri Yükleyin
```bash
pip install -r requirements.txt
```

### 4) Veritabanını Oluşturun
Python kabuğunu başlatın ve veritabanını oluşturun.
```bash
python
```
Açılan kabukta:
```python
from app import create_app
from app.models import db

app = create_app()
with app.app_context():
    db.create_all()
    print("Veritabanı başarıyla oluşturuldu!")
    exit()
```

Alternatif olarak, Python scripti ile:
```bash
python -c "from app import create_app; from app.models import db; app = create_app(); app.app_context().push(); db.create_all(); print('Veritabanı oluşturuldu!')"
```

### 5) Uygulamayı Çalıştırın
```bash
python run.py
```
Uygulama artık `http://127.0.0.1:5000` adresinde çalışıyor olacaktır.

---

## 📁 Proje Yapısı
```
kanban_projesi/
├── app/
│   ├── __init__.py          # Flask uygulama factory
│   ├── models.py            # Veritabanı modelleri
│   ├── routes.py            # API endpoint'leri
│   ├── main_routes.py       # Web sayfası route'ları
│   ├── decorators.py        # JWT token doğrulama dekoratörü
│   ├── templates/           # Jinja2 HTML şablonları
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── dashboard.html
│   │   └── project_detail.html
│   └── static/
│       └── js/
│           ├── auth.js      # Kimlik doğrulama işlemleri
│           └── main.js      # Genel yardımcı fonksiyonlar
├── config.py                # Uygulama konfigürasyonu
├── run.py                   # Uygulama başlatma dosyası
├── requirements.txt         # Python bağımlılıkları
├── README.md               # Proje dokümantasyonu
└── .gitignore              # Git ignore dosyası
```

## 🔐 Notlar
- JWT token, giriş sonrası `localStorage` içine kaydedilir ve korunan endpoint’lere istek atarken `Authorization: Bearer <token>` başlığıyla gönderilir.
- Oturum kapatma (Çıkış Yap) ile token temizlenir ve kullanıcı giriş sayfasına yönlendirilir.

## 🧪 API Testi
- Postman ile `register`, `login`, `projects`, `tasks` uçları test edilebilir.
- Korunan endpointler için `Authorization: Bearer <token>` başlığını eklemeyi unutmayın.

## 📝 Lisans
Bu proje [MIT Lisansı](LICENSE) altında lisanslanmıştır. Eğitim amaçlı hazırlanmıştır.


