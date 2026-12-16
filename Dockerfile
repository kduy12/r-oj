FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DATA_DIR=/app/data \
    PORT=5000

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
RUN chmod +x entrypoint.sh && mkdir -p /app/data && useradd -m -u 1000 roj && chown -R roj:roj /app

USER roj

EXPOSE 5000
ENTRYPOINT ["./entrypoint.sh"]
