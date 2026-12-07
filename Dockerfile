# 2nd dockerfile : suggested by chatgpt

# Use lightweight Python base image
FROM python:3.11-slim

# Prevent Python from generating bytecode
ENV PYTHONDONTWRITEBYTECODE=1

# Display Python logs immediately
ENV PYTHONUNBUFFERED=1

# Application working directory
WORKDIR /app

# Install dependencies first for Docker layer caching
COPY requirements.txt .

RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# Copy application source code
COPY . .

# Create and use a non-root application user
RUN useradd --create-home appuser \
    && chown -R appuser:appuser /app

USER appuser

# Flask application port
EXPOSE 5000

# Run using Gunicorn instead of Flask development server
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "--access-logfile", "-", "--error-logfile", "-", "tictactoe_flask:app"]
