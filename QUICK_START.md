# Quick Start Guide

## 🚀 Get Started in 3 Steps

### Option 1: Docker (Recommended)
```bash
docker-compose up -d
curl http://localhost:5000/health
```

### Option 2: Local Development
```bash
pip install -r requirements.txt
python app.py
```

## 📝 Test the API

```bash
# Create a task
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"My first task","status":"pending"}'

# Get all tasks
curl http://localhost:5000/api/tasks

# Update task
curl -X PUT http://localhost:5000/api/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"status":"completed"}'

# Delete task
curl -X DELETE http://localhost:5000/api/tasks/1
```

## 🧪 Run Tests

```bash
pytest --cov=app tests/
```

## 📖 Full Documentation

See [README.md](README.md) for complete documentation.
