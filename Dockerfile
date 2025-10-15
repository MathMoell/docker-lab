# Base image
FROM python:3.11-alpine

# Working directory
WORKDIR /app

# Kopeeri sõltuvused ja installi (layer caching optimeeritud)
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Kopeeri kood
COPY . .

# Expose port
EXPOSE 5000

# Käivita app
CMD ["python", "app.py"]
