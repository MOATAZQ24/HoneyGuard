# ==============================================================================
# Dockerfile for HoneyGuard Deception Node
# Maintained by MOATAZQ24
# ==============================================================================

# Use a slim Python base image for smaller footprint
FROM python:3.11-slim

# Set metadata for the Docker image
LABEL maintainer="MOATAZQ24 <your-email@example.com>"
LABEL project="HoneyGuard"
LABEL version="1.0.0"
LABEL description="Container for HoneyGuard honeypot services and Intel API."

# Set the working directory inside the container
WORKDIR /app

# Copy requirements file and install Python dependencies
# Using --no-cache-dir to reduce image size
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the entire project directory into the container
# This includes src/, api/, config/, scripts/, etc.
COPY . .

# Set environment variables for Python to ensure logs are flushed immediately
ENV PYTHONUNBUFFERED=1

# Expose the ports for various honeypot services and the Intel API
EXPOSE 2222 # SSH Deception
EXPOSE 6379 # Redis Trap
EXPOSE 8081 # Web Admin Portal
EXPOSE 9000 # Intel API

# Command to start the HoneyGuard services and API
# This assumes a main entry point that orchestrates service startup
CMD ["python3", "src/main.py"] # Assuming src/main.py orchestrates services and API
