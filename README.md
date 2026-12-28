# Python Docker Ödevi – Görev Yönetim API

Python ve FastAPI kullanılarak geliştirilmiş, Docker ile konteynerleştirilmiş ve Render üzerinde yayınlanmış basit bir görev yönetim API'si.

## 🚀 Canlı Uygulama

**Uygulama Durumu:** 🟢 Live

- **Canlı API:** https://python-docker-odev.onrender.com
- **Swagger UI:** https://python-docker-odev.onrender.com/docs
- **Health Check:** https://python-docker-odev.onrender.com/health

## 🛠️ Kullanılan Teknolojiler

- Python 3.11
- FastAPI
- Uvicorn
- Docker
- Dockerfile (`python:3.11-slim`)
- Render
- Git ve GitHub

## 📌 API Endpoint'leri

| Method | Endpoint | Açıklama |
|---|---|---|
| GET | `/` | API ana sayfası |
| GET | `/health` | Uygulama sağlık kontrolü |
| GET | `/tasks` | Görevleri listeler |
| POST | `/tasks` | Yeni görev oluşturur |
| DELETE | `/tasks/{task_id}` | Görevi siler |

## 💻 Yerel Ortamda Çalıştırma

### 1. Repoyu klonla

```bash
git clone https://github.com/esma84/python-docker-odev.git
cd python-docker-odev
```

### 2. Sanal ortam oluştur

```bash
python -m venv .venv
```

### 3. Bağımlılıkları yükle

```bash
pip install -r requirements.txt
```

### 4. Uygulamayı başlat

```bash
uvicorn main:app --reload
```

Uygulama adresi: http://127.0.0.1:8000

Swagger: http://127.0.0.1:8000/docs

## 🐳 Docker ile Çalıştırma

### Docker imajını oluştur

```bash
docker build -t python-docker-odev .
```

### Konteyneri başlat

```bash
docker run -d -p 8000:8000 -e PORT=8000 --name gorev-api python-docker-odev
```

Uygulama: http://localhost:8000

## ⚙️ Environment Variables

Uygulamanın çalışma ortamı `APP_ENV` değişkeniyle belirlenir.

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `APP_ENV` | `development` | Uygulamanın çalışma ortamı |

Render üzerinde `APP_ENV=production` olarak tanımlanmıştır.

Health endpoint örnek yanıtı:

```json
{
  "status": "ok",
  "environment": "production"
}
```

## ☁️ Deployment

Uygulama Docker kullanılarak Render üzerinde yayınlanmıştır.

- Kaynak kod: GitHub
- Container: Docker
- Python imajı: Python 3.11-slim
- Hosting: Render

## 📝 Not

Bu eğitim projesinde görevler uygulamanın belleğinde tutulmaktadır. Kalıcı veritabanı entegrasyonu bulunmamaktadır. Uygulama yeniden başladığında bellekteki görevler sıfırlanabilir.

---

**Geliştirme amacı:** Python API geliştirme, Docker ile konteynerleştirme, environment variable yönetimi ve bulut ortamına deployment süreçlerini uygulamalı öğrenmek.
