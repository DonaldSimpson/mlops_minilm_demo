# Use Python 3.11 slim image for smaller size
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    git \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY train.py .
COPY train_light.py .
COPY health_check.py .
COPY download_model.py .

# Create directory for MLflow artifacts
RUN mkdir -p /app/mlruns

# Expose MLflow UI port
EXPOSE 5000

# Set environment variables
ENV MLFLOW_BACKEND_STORE_URI=file:///app/mlruns
ENV MLFLOW_DEFAULT_ARTIFACT_ROOT=/app/mlruns

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python health_check.py

# Default command
CMD ["python", "train.py"]
