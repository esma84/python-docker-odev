FROM python:3.11-slim

# Logların beklemeden görünmesini sağlar, .pyc dosyası üretilmesini engeller
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

# Dışarıdan PORT verilmezse 8000 kullanılır
ENV PORT=8000

WORKDIR /app

# Önce bağımlılıklar: main.py değişince bu katman önbellekten gelir
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY main.py .

# Uygulama root yerine kısıtlı yetkili bir kullanıcıyla çalışır
RUN useradd --uid 10001 --no-create-home --shell /usr/sbin/nologin appuser
USER appuser

EXPOSE 8000

# $PORT değerini okumak için sh gerekir; exec, uvicorn'un durdurma sinyalini almasını sağlar
CMD ["sh", "-c", "exec uvicorn main:app --host 0.0.0.0 --port ${PORT:-8000}"]
