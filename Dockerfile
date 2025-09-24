# Use Python 3.9 slim image as base
FROM python:3.9-slim

# Install system dependencies for Firefox and geckodriver
RUN apt-get update && apt-get install -y \
    wget \
    curl \
    firefox-esr \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the project files
COPY . .

# Command to run the application
CMD ["python", "scrape_demo.py"]
