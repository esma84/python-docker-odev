# Python Docker Ödevi – Görev Yönetim API

Python ve FastAPI kullanılarak geliştirilmiş, Docker ile konteynerleştirilmiş ve Render üzerinde yayınlanmış basit bir görev yönetim API'si.

## 🚀 Canlı Uygulama

**Uygulama Durumu:** 🟢 Live

- **Canlı API:** https://python-docker-odev.onrender.com
- **Swagger UI:** https://python-docker-odev.onrender.com/docs
- **Health Check:** https://python-docker-odev.onrender.com/health

## ✨ Özellikler

- Görev ekleme, listeleme ve silme
- Görev başlığı doğrulaması ve görev sayısı sınırı
- Sağlık kontrolü endpoint'i
- Swagger UI ile etkileşimli API dokümantasyonu
- Ortam değişkenleriyle yapılandırma
- Root olmayan kullanıcıyla çalışan Docker konteyneri
- pytest ile otomatik testler

## 🛠️ Kullanılan Teknolojiler

- Python 3.11+
- FastAPI
- Uvicorn
- pytest
- Docker (`python:3.11-slim`)
- Render
- Git ve GitHub

## 📌 API Endpoint'leri

| Method | Endpoint | Açıklama |
|---|---|---|
| GET | `/` | API'nin çalıştığını bildirir |
| GET | `/health` | Sağlık durumunu ve çalışma ortamını döndürür |
| GET | `/tasks` | Görevleri listeler |
| POST | `/tasks` | Yeni görev oluşturur |
| DELETE | `/tasks/{task_id}` | Görevi siler |

Yeni görev için örnek istek gövdesi:

```json
{
  "title": "Süt al"
}
```

Örnek yanıt:

```json
{
  "id": 1,
  "title": "Süt al"
}
```

### HTTP yanıtları

| Endpoint | Başarılı | Hata |
|---|---|---|
| `GET /` | `200` | – |
| `GET /health` | `200` | – |
| `GET /tasks` | `200` | – |
| `POST /tasks` | `201` | `409` görev sınırı dolu, `422` başlık eksik veya geçersiz |
| `DELETE /tasks/{task_id}` | `200` | `404` görev bulunamadı, `422` geçersiz `task_id` |

### Kurallar ve sınırlar

- **Başlık:** Baştaki ve sondaki boşluklar temizlenir. Kalan metin 1-200 karakter olmalıdır, aksi hâlde `422` döner.
- **Görev sayısı:** En fazla 1000 görev saklanır. Sınır dolduğunda yeni görev isteği `409` döndürür:

  ```json
  {
    "detail": "En fazla 1000 görev eklenebilir"
  }
  ```

  Bir görev silindiğinde yeniden görev eklenebilir.

## 💻 Yerel Ortamda Çalıştırma

Aşağıdaki komutlar Windows PowerShell içindir.

### Gereksinimler

- Python 3.11 veya üzeri
- Git

Docker imajı `python:3.11-slim` kullanır. Uygulamayı yalnızca Docker ile çalıştıracaksanız bilgisayarınızda Python kurulu olması gerekmez.

### 1. Repoyu klonla

```powershell
git clone https://github.com/esma84/python-docker-odev.git
cd python-docker-odev
```

### 2. Sanal ortam oluştur ve etkinleştir

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Etkinleştirme başarılıysa satırın başında `(.venv)` görünür.

PowerShell betiğin çalışmasını engellerse önce şu komutu çalıştırıp etkinleştirmeyi tekrar deneyin:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Bu ayar yalnızca açık olan PowerShell oturumunda geçerlidir; pencere kapanınca eski hâline döner.

### 3. Bağımlılıkları yükle

Yalnızca uygulamayı çalıştırmak için:

```powershell
pip install -r requirements.txt
```

Testleri de çalıştırmak için (uygulama bağımlılıklarını da yükler):

```powershell
pip install -r requirements-dev.txt
```

### 4. Uygulamayı başlat

```powershell
uvicorn main:app --port 8000
```

- Uygulama: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs

Farklı bir port için `--port` değerini değiştirin. Yerelde `PORT` ortam değişkeni kullanılmaz. Geliştirme sırasında kod değişince sunucunun kendiliğinden yenilenmesi için komuta `--reload` ekleyin.

## 🧪 Testler

`requirements-dev.txt` yüklendikten sonra:

```powershell
python -m pytest -v
```

Testler sunucuyu başlatmayı gerektirmez.

## 🐳 Docker ile Çalıştırma

### İmajı oluştur

```powershell
docker build -t python-docker-odev .
```

### Konteyneri başlat

```powershell
docker run -d -p 8000:8000 --name gorev-api python-docker-odev
```

Uygulama: http://localhost:8000

Durdurmak ve silmek için:

```powershell
docker stop gorev-api
docker rm gorev-api
```

### Farklı port kullanma

Konteynerin içindeki port `PORT` ortam değişkeniyle belirlenir, verilmezse `8000` kullanılır. `-p` seçeneğindeki ikinci sayı `PORT` ile aynı olmalıdır:

```powershell
docker run -d -e PORT=5000 -p 5000:5000 --name gorev-api-5000 python-docker-odev
```

Uygulama: http://localhost:5000

### Güvenlik: root olmayan kullanıcı

Konteyner root yerine kısıtlı yetkili `appuser` (UID 10001) kullanıcısıyla çalışır. Bu kullanıcı uygulama dosyalarını okuyabilir ama değiştiremez. `gorev-api` konteyneri çalışırken kontrol etmek için:

```powershell
docker exec gorev-api id
```

## ⚙️ Environment Variables

| Değişken | Varsayılan | Açıklama |
|---|---|---|
| `APP_ENV` | `development` | `/health` yanıtında gösterilen çalışma ortamı |
| `PORT` | `8000` | Docker konteynerinde sunucunun dinlediği port |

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
- Python imajı: `python:3.11-slim`
- Hosting: Render

## 📝 Veri Saklama

Görevler veritabanında değil, uygulamanın belleğinde (RAM) tutulur. **Sunucu yeniden başladığında bütün görevler silinir.** Bu, eğitim amaçlı proje için bilinçli bir tercihtir.

---

**Geliştirme amacı:** Python API geliştirme, Docker ile konteynerleştirme, environment variable yönetimi ve bulut ortamına deployment süreçlerini uygulamalı öğrenmek.
