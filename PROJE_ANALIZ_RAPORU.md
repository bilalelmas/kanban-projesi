# Kanban Projesi - Detaylı Analiz Raporu

**Rapor Tarihi:** 2025  
**Proje Adı:** Kanban Tarzı Görev Yönetim Panosu  
**Geliştirme Süresi:** 20 günlük yazılım geliştirme stajı

---

## 📋 İçindekiler

1. [Proje Genel Bakış](#1-proje-genel-bakış)
2. [Mimari ve Proje Yapısı](#2-mimari-ve-proje-yapısı)
3. [Backend Analizi](#3-backend-analizi)
4. [Frontend Analizi](#4-frontend-analizi)
5. [Veritabanı Yapısı](#5-veritabanı-yapısı)
6. [Güvenlik Analizi](#6-güvenlik-analizi)
7. [API Endpoints](#7-api-endpoints)
8. [Kullanılan Teknolojiler](#8-kullanılan-teknolojiler)
9. [Kod Kalitesi ve İyileştirme Önerileri](#9-kod-kalitesi-ve-iyileştirme-önerileri)
10. [Sonuç ve Değerlendirme](#10-sonuç-ve-değerlendirme)

---

## 1. Proje Genel Bakış

### 1.1 Proje Amacı
Bu proje, kullanıcıların projelerini ve görevlerini yönetebileceği, modern ve interaktif bir web uygulamasıdır. Kanban metodolojisini kullanarak görevlerin "Yapılacak", "Yapılıyor" ve "Tamamlandı" sütunları arasında sürükle-bırak ile yönetilmesini sağlar.

### 1.2 Temel Özellikler
- ✅ Kullanıcı kayıt ve giriş sistemi
- ✅ JWT tabanlı yetkilendirme
- ✅ Proje oluşturma, listeleme ve silme
- ✅ Görev ekleme, listeleme, güncelleme ve silme
- ✅ Sürükle-bırak ile görev durumu güncelleme
- ✅ Dinamik ve modern kullanıcı arayüzü
- ✅ Responsive tasarım

---

## 2. Mimari ve Proje Yapısı

### 2.1 Proje Dizin Yapısı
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
├── veritabani.db           # SQLite veritabanı dosyası
└── README.md               # Proje dokümantasyonu
```

### 2.2 Mimari Yaklaşım
Proje **MVC (Model-View-Controller)** benzeri bir yapı kullanmaktadır:
- **Model:** `app/models.py` - Veritabanı modelleri
- **View:** `app/templates/` - HTML şablonları
- **Controller:** `app/routes.py` ve `app/main_routes.py` - İş mantığı ve route'lar

### 2.3 Blueprint Yapısı
Flask Blueprint pattern kullanılarak kod organizasyonu sağlanmıştır:
- **API Blueprint** (`routes.py`): RESTful API endpoint'leri
- **Main Blueprint** (`main_routes.py`): Web sayfası route'ları

---

## 3. Backend Analizi

### 3.1 Uygulama Başlatma (`app/__init__.py`)
```python
def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    db.init_app(app)
    
    # Blueprint'leri kaydet
    app.register_blueprint(api_blueprint, url_prefix='/api')
    app.register_blueprint(main_blueprint)
    
    return app
```

**Özellikler:**
- Application Factory pattern kullanılmış
- Konfigürasyon sınıfı ile yapılandırma
- Blueprint'ler ile modüler yapı

### 3.2 Veritabanı Modelleri (`app/models.py`)

#### 3.2.1 User Modeli
```python
class User(db.Model):
    __tablename__ = 'kullanicilar'
    id = db.Column(db.Integer, primary_key=True)
    eposta = db.Column(db.String(120), unique=True, nullable=False)
    sifre_hash = db.Column(db.String(128), nullable=False)
    olusturma_tarihi = db.Column(db.DateTime, default=datetime.utcnow)
    projeler = db.relationship('Project', backref='sahip', lazy=True, cascade="all, delete-orphan")
```

**Özellikler:**
- E-posta benzersizlik kontrolü
- Şifre hash'lenerek saklanıyor
- Cascade delete: Kullanıcı silindiğinde projeleri de silinir

#### 3.2.2 Project Modeli
```python
class Project(db.Model):
    __tablename__ = 'projeler'
    id = db.Column(db.Integer, primary_key=True)
    proje_adi = db.Column(db.String(100), nullable=False)
    aciklama = db.Column(db.Text, nullable=True)
    olusturma_tarihi = db.Column(db.DateTime, default=datetime.utcnow)
    kullanici_id = db.Column(db.Integer, db.ForeignKey('kullanicilar.id'), nullable=False)
    gorevler = db.relationship('Task', backref='proje', lazy=True, cascade="all, delete-orphan")
```

**Özellikler:**
- Foreign key ile kullanıcıya bağlı
- Cascade delete: Proje silindiğinde görevleri de silinir

#### 3.2.3 Task Modeli
```python
class Task(db.Model):
    __tablename__ = 'gorevler'
    id = db.Column(db.Integer, primary_key=True)
    gorev_basligi = db.Column(db.String(200), nullable=False)
    durum = db.Column(db.String(20), nullable=False, default='Yapılacak')
    olusturma_tarihi = db.Column(db.DateTime, default=datetime.utcnow)
    proje_id = db.Column(db.Integer, db.ForeignKey('projeler.id'), nullable=False)
```

**Özellikler:**
- Durum: 'Yapılacak', 'Yapılıyor', 'Tamamlandı'
- Foreign key ile projeye bağlı
- Varsayılan durum: 'Yapılacak'

### 3.3 API Route'ları (`app/routes.py`)

#### 3.3.1 Kimlik Doğrulama Endpoint'leri

**POST /api/register**
- Yeni kullanıcı kaydı
- Şifre hash'lenerek saklanıyor (pbkdf2:sha256)
- E-posta benzersizlik kontrolü
- HTTP 201 (Created) veya 409 (Conflict) döner

**POST /api/login**
- Kullanıcı girişi
- JWT token oluşturulur (24 saat geçerli)
- HTTP 200 (OK) veya 401 (Unauthorized) döner

#### 3.3.2 Proje Yönetimi Endpoint'leri

**GET /api/projects** (Korumalı)
- Kullanıcının tüm projelerini listeler
- JWT token gereklidir

**POST /api/projects** (Korumalı)
- Yeni proje oluşturur
- Proje adı zorunlu, açıklama opsiyonel

**DELETE /api/projects/<project_id>** (Korumalı)
- Projeyi ve bağlı görevleri siler
- Sadece proje sahibi silebilir

#### 3.3.3 Görev Yönetimi Endpoint'leri

**GET /api/projects/<project_id>/tasks** (Korumalı)
- Belirli bir projenin tüm görevlerini listeler
- Proje sahibi kontrolü yapılır

**POST /api/projects/<project_id>/tasks** (Korumalı)
- Yeni görev ekler
- Görev başlığı zorunlu
- Varsayılan durum: 'Yapılacak'

**PUT /api/tasks/<task_id>** (Korumalı)
- Görev durumunu günceller
- Geçerli durumlar: 'Yapılacak', 'Yapılıyor', 'Tamamlandı'

**DELETE /api/tasks/<task_id>** (Korumalı)
- Görevi siler
- Sadece görevin projesinin sahibi silebilir

#### 3.3.4 Hata Yönetimi
- 404 Not Found: Özel JSON cevabı
- 403 Forbidden: Yetki hatası
- 500 Internal Server Error: Sunucu hatası

### 3.4 JWT Token Doğrulama (`app/decorators.py`)

```python
@token_required
def protected_route(current_user):
    # current_user otomatik olarak enjekte edilir
    pass
```

**Özellikler:**
- Authorization header'dan Bearer token alınır
- Token doğrulanır ve kullanıcı bilgisi çıkarılır
- Süresi dolmuş token kontrolü
- Hatalı token durumunda 401 döner

### 3.5 Web Route'ları (`app/main_routes.py`)

- `GET /` - Ana sayfa
- `GET /login` - Giriş sayfası
- `GET /register` - Kayıt sayfası
- `GET /dashboard` - Kontrol paneli
- `GET /project/<project_id>` - Proje detay sayfası

---

## 4. Frontend Analizi

### 4.1 Template Yapısı

#### 4.1.1 Base Template (`base.html`)
**Özellikler:**
- Bootstrap 5.3.3 kullanılıyor
- Font Awesome 6.0.0 ikonları
- SortableJS kütüphanesi (sürükle-bırak)
- Responsive navbar
- Dinamik navigasyon (giriş yapmış/yapmamış kullanıcılar)
- Loading spinner
- Alert placeholder
- Genel silme onay modalı

#### 4.1.2 Sayfa Şablonları

**index.html**
- Hoş geldin mesajı
- Basit landing page

**login.html**
- E-posta ve şifre formu
- JavaScript ile AJAX gönderimi

**register.html**
- Kayıt formu
- E-posta ve şifre alanları

**dashboard.html**
- Proje listesi (kart görünümü)
- Yeni proje oluşturma modalı
- Proje silme butonu
- Proje detayına yönlendirme linki
- Inline JavaScript ile dinamik içerik

**project_detail.html**
- Üç sütunlu Kanban panosu
- Yeni görev ekleme formu
- SortableJS ile sürükle-bırak
- Görev silme butonu
- Inline JavaScript ile dinamik içerik

### 4.2 JavaScript Dosyaları

#### 4.2.1 auth.js
**Fonksiyonlar:**
- `showAlert()`: Bildirim gösterme fonksiyonu
- Kayıt formu işleme
- Giriş formu işleme
- Token localStorage'a kaydetme
- Başarılı işlem sonrası yönlendirme

**Özellikler:**
- Async/await kullanımı
- Hata yönetimi
- Spinner gösterimi
- Otomatik bildirim kapanma (4 saniye)

#### 4.2.2 main.js
**Fonksiyonlar:**
- `showSpinner()` / `hideSpinner()`: Loading göstergesi
- Navbar görünürlük kontrolü (token bazlı)
- Çıkış yapma işlemi
- Token temizleme

**Özellikler:**
- Global fonksiyonlar window objesine ekleniyor
- Token kontrolü ile dinamik UI

### 4.3 Frontend İş Akışı

1. **Kullanıcı Kaydı:**
   - Form gönderimi → API çağrısı → Başarı mesajı → Login sayfasına yönlendirme

2. **Kullanıcı Girişi:**
   - Form gönderimi → API çağrısı → Token kaydetme → Dashboard'a yönlendirme

3. **Proje Yönetimi:**
   - Token kontrolü → API'den proje listesi → Dinamik kart oluşturma
   - Yeni proje: Modal form → API çağrısı → Liste güncelleme
   - Proje silme: Onay modalı → API çağrısı → Liste güncelleme

4. **Görev Yönetimi:**
   - Token kontrolü → API'den görev listesi → Sütunlara dağıtma
   - Yeni görev: Form gönderimi → API çağrısı → Liste güncelleme
   - Durum güncelleme: SortableJS onEnd event → API çağrısı
   - Görev silme: Onay modalı → API çağrısı → Liste güncelleme

---

## 5. Veritabanı Yapısı

### 5.1 Tablo İlişkileri

```
kullanicilar (User)
    │
    ├─── 1:N ───> projeler (Project)
                        │
                        ├─── 1:N ───> gorevler (Task)
```

### 5.2 Tablo Detayları

**kullanicilar**
- `id` (PK, Integer)
- `eposta` (String(120), Unique, Not Null)
- `sifre_hash` (String(128), Not Null)
- `olusturma_tarihi` (DateTime, Default: UTC now)

**projeler**
- `id` (PK, Integer)
- `proje_adi` (String(100), Not Null)
- `aciklama` (Text, Nullable)
- `olusturma_tarihi` (DateTime, Default: UTC now)
- `kullanici_id` (FK → kullanicilar.id, Not Null)

**gorevler**
- `id` (PK, Integer)
- `gorev_basligi` (String(200), Not Null)
- `durum` (String(20), Not Null, Default: 'Yapılacak')
- `olusturma_tarihi` (DateTime, Default: UTC now)
- `proje_id` (FK → projeler.id, Not Null)

### 5.3 Cascade Delete
- Kullanıcı silindiğinde → Projeleri ve görevleri silinir
- Proje silindiğinde → Görevleri silinir

---

## 6. Güvenlik Analizi

### 6.1 Güvenlik Özellikleri ✅

1. **Şifre Güvenliği:**
   - Werkzeug'un `generate_password_hash` kullanılıyor
   - PBKDF2-SHA256 hash algoritması
   - Şifreler düz metin olarak saklanmıyor

2. **JWT Token:**
   - 24 saatlik geçerlilik süresi
   - HS256 algoritması ile imzalanıyor
   - Secret key ile doğrulanıyor

3. **Yetkilendirme:**
   - Tüm korumalı endpoint'ler `@token_required` dekoratörü ile korunuyor
   - Proje/görev sahiplik kontrolü yapılıyor
   - 403 Forbidden hatası ile yetkisiz erişim engelleniyor

4. **SQL Injection Koruması:**
   - SQLAlchemy ORM kullanımı (parametreli sorgular)
   - Raw SQL sorgusu yok

### 6.2 Güvenlik İyileştirme Önerileri ⚠️

1. **Secret Key:**
   - Şu an hardcoded: `'cok-gizli-bir-anahtar'`
   - **Öneri:** Ortam değişkeninden alınmalı veya güçlü bir key oluşturulmalı

2. **CORS:**
   - CORS ayarları yok
   - **Öneri:** Production'da CORS politikası eklenmeli

3. **Rate Limiting:**
   - API endpoint'lerinde rate limiting yok
   - **Öneri:** Flask-Limiter ile brute-force saldırılarına karşı koruma

4. **Input Validation:**
   - Bazı endpoint'lerde eksik validasyon var
   - **Öneri:** Flask-WTF veya marshmallow ile validasyon

5. **HTTPS:**
   - Development'ta HTTP kullanılıyor
   - **Öneri:** Production'da HTTPS zorunlu olmalı

6. **Token Refresh:**
   - Refresh token mekanizması yok
   - **Öneri:** Access token + Refresh token pattern'i eklenebilir

---

## 7. API Endpoints

### 7.1 Endpoint Özeti

| Method | Endpoint | Auth | Açıklama |
|--------|----------|------|----------|
| POST | `/api/register` | ❌ | Kullanıcı kaydı |
| POST | `/api/login` | ❌ | Kullanıcı girişi |
| GET | `/api/projects` | ✅ | Proje listesi |
| POST | `/api/projects` | ✅ | Yeni proje oluştur |
| DELETE | `/api/projects/<id>` | ✅ | Proje sil |
| GET | `/api/projects/<id>/tasks` | ✅ | Görev listesi |
| POST | `/api/projects/<id>/tasks` | ✅ | Yeni görev ekle |
| PUT | `/api/tasks/<id>` | ✅ | Görev durumu güncelle |
| DELETE | `/api/tasks/<id>` | ✅ | Görev sil |

### 7.2 Request/Response Örnekleri

**POST /api/register**
```json
Request:
{
  "eposta": "user@example.com",
  "sifre": "password123"
}

Response (201):
{
  "message": "Kullanıcı başarıyla oluşturuldu!"
}
```

**POST /api/login**
```json
Request:
{
  "eposta": "user@example.com",
  "sifre": "password123"
}

Response (200):
{
  "token": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

**GET /api/projects**
```json
Headers:
Authorization: Bearer <token>

Response (200):
{
  "projects": [
    {
      "id": 1,
      "proje_adi": "Web Sitesi",
      "aciklama": "Yeni web sitesi projesi",
      "olusturma_tarihi": "2025-01-15T10:30:00"
    }
  ]
}
```

---

## 8. Kullanılan Teknolojiler

### 8.1 Backend
- **Python 3.9+**
- **Flask 3.1.2** - Web framework
- **Flask-SQLAlchemy 3.1.1** - ORM
- **PyJWT 2.10.1** - JWT token işlemleri
- **SQLite** - Veritabanı (development)

### 8.2 Frontend
- **HTML5** - Yapısal markup
- **CSS3** - Stil
- **Bootstrap 5.3.3** - CSS framework
- **JavaScript (ES6+)** - İstemci tarafı mantık
- **SortableJS** - Sürükle-bırak kütüphanesi
- **Font Awesome 6.0.0** - İkonlar
- **Jinja2** - Template engine

### 8.3 Development Tools
- **Postman** - API testi

---

## 9. Kod Kalitesi ve İyileştirme Önerileri

### 9.1 Güçlü Yönler ✅

1. **Modüler Yapı:**
   - Blueprint pattern kullanımı
   - Separation of concerns
   - Kod organizasyonu iyi

2. **Kod Tekrarı:**
   - Decorator pattern ile token doğrulama
   - Yardımcı fonksiyonlar (showAlert, showSpinner)

3. **Hata Yönetimi:**
   - Try-catch blokları
   - HTTP status kodları doğru kullanılmış
   - Özel hata handler'ları

4. **Kullanıcı Deneyimi:**
   - Loading spinner
   - Bildirim sistemi
   - Onay modalı

### 9.2 İyileştirme Önerileri 🔧

#### 9.2.1 Backend İyileştirmeleri

1. **Input Validation:**
   ```python
   # Örnek: Flask-WTF kullanımı
   from flask_wtf import FlaskForm
   from wtforms import StringField, validators
   
   class ProjectForm(FlaskForm):
       proje_adi = StringField('Proje Adı', [validators.Length(min=1, max=100)])
   ```

2. **Error Handling:**
   ```python
   # Daha detaylı hata mesajları
   @api.errorhandler(ValidationError)
   def handle_validation_error(e):
       return jsonify({'error': str(e)}), 400
   ```

3. **Logging:**
   ```python
   import logging
   app.logger.error('Hata mesajı')
   ```

4. **Pagination:**
   - Proje ve görev listelerinde sayfalama eklenebilir

5. **Database Migrations:**
   - Flask-Migrate ile veritabanı versiyonlama

6. **Environment Variables:**
   ```python
   # .env dosyası kullanımı
   from dotenv import load_dotenv
   SECRET_KEY = os.getenv('SECRET_KEY')
   ```

#### 9.2.2 Frontend İyileştirmeleri

1. **JavaScript Modülerleştirme:**
   - ES6 modules kullanımı
   - Ayrı dosyalara bölme (dashboard.js, project.js)

2. **Error Handling:**
   ```javascript
   // Daha iyi hata yönetimi
   try {
       const response = await fetch(...);
       if (!response.ok) {
           const error = await response.json();
           throw new Error(error.message);
       }
   } catch (error) {
       showAlert(error.message, 'danger');
   }
   ```

3. **Loading States:**
   - Daha detaylı loading durumları
   - Skeleton screens

4. **Form Validation:**
   - İstemci tarafı validasyon
   - Real-time feedback

5. **State Management:**
   - Büyük projelerde Redux/Vuex gibi state management

6. **Code Splitting:**
   - Lazy loading
   - Route-based code splitting

#### 9.2.3 Genel İyileştirmeler

1. **Testing:**
   - Unit testler (pytest)
   - Integration testler
   - Frontend testler (Jest)

2. **Documentation:**
   - API dokümantasyonu (Swagger/OpenAPI)
   - Code comments

3. **CI/CD:**
   - GitHub Actions
   - Otomatik test
   - Deployment pipeline

4. **Performance:**
   - Database indexing
   - Caching (Redis)
   - CDN kullanımı

5. **Accessibility:**
   - ARIA labels
   - Keyboard navigation
   - Screen reader desteği

---

## 10. Sonuç ve Değerlendirme

### 10.1 Proje Başarıları 🎯

1. ✅ **Fonksiyonel Gereksinimler:** Tüm temel özellikler başarıyla implemente edilmiş
2. ✅ **Modern Teknolojiler:** Güncel teknoloji stack'i kullanılmış
3. ✅ **Kullanıcı Deneyimi:** Sezgisel ve kullanıcı dostu arayüz
4. ✅ **Güvenlik:** Temel güvenlik önlemleri alınmış
5. ✅ **Kod Organizasyonu:** Modüler ve bakımı kolay yapı

### 10.2 Geliştirme Alanları 📈

1. ⚠️ **Güvenlik:** Production için ek güvenlik önlemleri gerekli
2. ⚠️ **Test Coverage:** Test yazılmamış
3. ⚠️ **Dokümantasyon:** API dokümantasyonu eksik
4. ⚠️ **Error Handling:** Daha detaylı hata yönetimi
5. ⚠️ **Performance:** Büyük veri setleri için optimizasyon

### 10.3 Genel Değerlendirme

Bu proje, **20 günlük bir staj projesi** için oldukça başarılı bir çalışmadır. Temel Kanban işlevselliği, kullanıcı yönetimi ve güvenlik önlemleri başarıyla uygulanmıştır. Kod yapısı temiz ve bakımı kolaydır. 

**Güçlü Yönler:**
- İyi organize edilmiş kod yapısı
- Modern teknoloji kullanımı
- Kullanıcı dostu arayüz
- Temel güvenlik önlemleri

**Geliştirilebilir Yönler:**
- Test coverage
- Production-ready güvenlik
- API dokümantasyonu
- Performance optimizasyonları

### 10.4 Sonraki Adımlar 🚀

1. **Kısa Vadeli:**
   - Unit testler ekle
   - Input validation iyileştir
   - Environment variables kullan
   - API dokümantasyonu ekle

2. **Orta Vadeli:**
   - CI/CD pipeline kur
   - Performance optimizasyonu
   - Caching mekanizması
   - Rate limiting

3. **Uzun Vadeli:**
   - Production deployment
   - Monitoring ve logging
   - Kullanıcı geri bildirimleri
   - Özellik genişletmeleri (etiketler, yorumlar, dosya ekleme)

---

## 📊 Proje İstatistikleri

- **Toplam Dosya Sayısı:** ~15 dosya
- **Python Dosyaları:** 6 dosya
- **HTML Şablonları:** 6 dosya
- **JavaScript Dosyaları:** 2 dosya
- **API Endpoint Sayısı:** 9 endpoint
- **Veritabanı Tablosu:** 3 tablo
- **Kullanılan Kütüphane:** 13 Python paketi

---

**Rapor Hazırlayan:** AI Assistant  
**Son Güncelleme:** 2025


