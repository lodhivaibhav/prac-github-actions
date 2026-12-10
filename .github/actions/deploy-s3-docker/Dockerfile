
# Use Python 3.12 as the base image
FROM python:3.12-slim

# Copy requirements file
COPY requirements.txt /requirements.txt

# Install Python dependencies
RUN pip install --no-cache-dir -r /requirements.txt

# Copy deployment script
COPY deployment.py /deployment.py

# Execute deployment script
CMD ["python", "/deployment.py"]
