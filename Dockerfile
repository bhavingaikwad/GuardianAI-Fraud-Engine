# Use a lightweight Python image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies for XGBoost
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the professional folder structure
COPY models/ ./models/
COPY data_sample/ ./data_sample/
COPY scripts/ ./scripts/
COPY app.py .

# Expose Streamlit port
EXPOSE 8501

# Command to launch the Fraud Engine
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]