# Base image
FROM python:3.11-slim

# Set work directory
WORKDIR /app

# Prevent Python from writing .pyc files and buffering output
ENV PYTHONUNBUFFERED=1
ENV APP_HOME=/app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt


# Copy project files
COPY . .
# Run Django app
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
