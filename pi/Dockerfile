FROM python:3.10-alpine

WORKDIR /app

# 🔧 System dependencies (CRITICAL for numpy/tflite)
RUN apk add --no-cache \
    gcc \
    musl-dev \
    libffi-dev \
    build-base \
    python3-dev \
    linux-headers

# Copy code
COPY . .

# Install Python deps
RUN pip install --no-cache-dir -r requirements.txt

# Cleanup (reduce size)
RUN apk del gcc build-base linux-headers python3-dev

CMD ["python", "api_server.py"]