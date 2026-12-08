
# Use Python 3 as the base Docker image
FROM python:3

# Copy requirements.txt from the local directory into the Docker image
COPY requirements.txt /requirements.txt

# Install all Python dependencies listed in requirements.txt
RUN pip install -r requirements.txt

# Copy the deployment Python script into the Docker image
COPY deployment.py /deployment.py

# Execute deployment.py when the container starts
CMD ["python", "/deployment.py"]
