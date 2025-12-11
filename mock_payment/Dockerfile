FROM python:3.11-slim

WORKDIR /app

# Қажетті пакеттерді орнату
RUN pip install --no-cache-dir \
    fastapi==0.95.0 \
    uvicorn[standard]==0.21.1 \
    pydantic==1.10.2

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]