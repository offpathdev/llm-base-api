FROM python:3.12-slim

WORKDIR /app

# Keep Python output unbuffered
ENV PYTHONUNBUFFERED=1

# Copy requirements and app
COPY requirements.txt ./

# Install system dependencies for llama-cpp-python and scientific packages
RUN apt-get update && \
    apt-get install -y --no-install-recommends build-essential cmake git libopenblas-dev libgomp1 pkg-config python3-dev && \
    rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

EXPOSE 8000

# Start uvicorn directly (no poetry)
CMD ["uvicorn", "app.app:app", "--host", "0.0.0.0", "--port", "8000"]