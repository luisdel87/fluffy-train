# Deployment Guide

## Quick Deployment Options

### Option 1: Docker Compose (Recommended for Production)

```bash
# Start the application
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f api

# Stop the application
docker-compose down
```

The API will be available at: `http://localhost:5000`

### Option 2: Docker (Manual)

```bash
# Build the image
docker build -t task-management-api:latest .

# Run the container
docker run -d \
  --name task-api \
  -p 5000:5000 \
  task-management-api:latest

# Check logs
docker logs -f task-api

# Stop and remove
docker stop task-api && docker rm task-api
```

### Option 3: Local Development

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

## Verification Steps

After deployment, verify the application is running:

### 1. Health Check
```bash
curl http://localhost:5000/health
```

Expected response:
```json
{
  "status": "healthy",
  "message": "Task Management API is running"
}
```

### 2. Create a Test Task
```bash
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"Test Task","description":"Testing deployment","status":"pending"}'
```

### 3. Retrieve All Tasks
```bash
curl http://localhost:5000/api/tasks
```

### 4. Run the Example Script
```bash
# Requires: pip install requests
python examples.py
```

## Environment Configuration

### Environment Variables

The application supports the following environment variables:

- `FLASK_APP`: Application entry point (default: `app.py`)
- `FLASK_ENV`: Environment mode (`development`, `production`)
- `FLASK_DEBUG`: Debug mode (`True`, `False`)

Example with Docker:
```bash
docker run -d \
  -e FLASK_ENV=production \
  -e FLASK_DEBUG=False \
  -p 5000:5000 \
  task-management-api:latest
```

Example with docker-compose:
```yaml
environment:
  - FLASK_ENV=production
  - FLASK_DEBUG=False
```

## Production Considerations

### Security
- [ ] Enable HTTPS/TLS encryption
- [ ] Add authentication/authorization
- [ ] Implement rate limiting
- [ ] Add CORS configuration if needed
- [ ] Use environment variables for secrets
- [ ] Disable debug mode

### Performance
- [ ] Use a production WSGI server (Gunicorn, uWSGI)
- [ ] Add database persistence (PostgreSQL, MongoDB)
- [ ] Implement caching (Redis)
- [ ] Add load balancing
- [ ] Configure logging and monitoring

### Monitoring
- [ ] Set up health check monitoring
- [ ] Configure log aggregation
- [ ] Add metrics collection (Prometheus)
- [ ] Set up alerting

## Troubleshooting

### Port Already in Use

If port 5000 is already in use:

```bash
# Option 1: Find and kill the process
lsof -i :5000  # macOS/Linux
# Kill the process: kill -9 <PID>

# Option 2: Use a different port
docker run -d -p 8080:5000 task-management-api:latest
```

### Container Won't Start

Check logs:
```bash
docker logs task-api
# or
docker-compose logs api
```

Common issues:
- Port conflict
- Missing dependencies
- Configuration errors

### Connection Refused

Ensure the container is running:
```bash
docker ps
# or
docker-compose ps
```

Check if the application is binding to the correct host:
- In `app.py`, ensure: `app.run(host='0.0.0.0', port=5000)`

## Testing in Production

### Run Unit Tests

```bash
# In local environment
pytest --cov=app tests/

# In Docker container
docker run --rm task-management-api:latest pytest tests/
```

### Load Testing

Use tools like Apache Bench or Locust:

```bash
# Apache Bench example
ab -n 1000 -c 10 http://localhost:5000/health
```

## Scaling

### Horizontal Scaling with Docker Compose

```yaml
version: '3.8'
services:
  api:
    build: .
    ports:
      - "5000-5002:5000"
    deploy:
      replicas: 3
```

### With Kubernetes

Create deployment manifests for Kubernetes deployment.

### With Docker Swarm

```bash
docker swarm init
docker stack deploy -c docker-compose.yml task-api
```

## Backup and Maintenance

Since this demo uses in-memory storage, data is not persisted. For production:

1. Implement database persistence
2. Set up regular database backups
3. Configure log rotation
4. Plan for zero-downtime deployments

## Support

For issues or questions:
- Check the README.md for detailed documentation
- Review the examples.py for usage patterns
- Run project_validation.py to verify setup
- Check application logs for errors

---

**Note**: This is a demonstration application. For production use, implement the security and performance considerations listed above.
