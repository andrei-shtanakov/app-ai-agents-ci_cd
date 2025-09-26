### Simple Python project for testing CI/CD pipeline with Flask web application in Docker container.

## Local Development:
```
# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Run application
python app.py

```
## Docker Build and Run:
```
# Build image
docker build -t flask-ci-cd-demo .

# Run container
docker run -p 5000:5000 flask-ci-cd-demo

# Run in background
docker run -d -p 5000:5000 --name flask-demo flask-ci-cd-demo

```
## Testing:

```
# Local testing
pytest tests/

# Testing in Docker
docker run --rm flask-ci-cd-demo pytest tests/

```

## Testing the Application

After launching, the application will be available at the following addresses:

http://localhost:5000 - main page

http://localhost:5000/health - health check (JSON)

http://localhost:5000/api/info - application information (JSON)

This project is ideal for testing CI/CD pipeline as it contains a simple web application, automated tests, Docker containerization and several endpoints for health checks.

