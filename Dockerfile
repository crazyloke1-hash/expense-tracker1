FROM python:3.11-slim

WORKDIR /app

# Copy application files
COPY app.py .

# Install any dependencies if needed
RUN pip install --no-cache-dir -r requirements.txt 2>/dev/null || true

# Create data directory
RUN mkdir -p /app/data

# Set environment variable
ENV APP_VERSION=v2

EXPOSE 8000

CMD ["python", "app.py"]
