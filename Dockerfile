# Python 3.12 slim image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Install system packages and certificates
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    curl \
    ca-certificates \
    && update-ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Upgrade certificates
RUN apt-get update && apt-get install -y --only-upgrade ca-certificates

# Install Python packages
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Expose port
EXPOSE 8000

# Default CMD (Gunicorn)
CMD ["gunicorn", "todo_project.wsgi:application", "--bind", "0.0.0.0:8000"]