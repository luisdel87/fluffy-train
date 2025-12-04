# Task Management API

A comprehensive demonstration REST API application showcasing professional software development practices including proper code organization, testing, containerization, and CI/CD automation.

## Project Description

This is a simple but complete Task Management API built with Flask. It demonstrates:

- ✅ Clean REST API design with CRUD operations
- ✅ Proper project structure and code organization
- ✅ Comprehensive unit testing with pytest
- ✅ Input validation and error handling
- ✅ Docker containerization
- ✅ Docker Compose for easy deployment
- ✅ CI/CD pipeline with GitHub Actions
- ✅ Clear documentation and code comments

## Technology Stack

- **Framework**: Flask 3.0.0 (Python web framework)
- **Testing**: pytest with coverage reporting
- **Containerization**: Docker & Docker Compose
- **CI/CD**: GitHub Actions
- **Language**: Python 3.11

## Project Structure

```
fluffy-train/
├── app/
│   ├── __init__.py          # Application factory
│   ├── models.py            # Data models and storage
│   ├── routes.py            # API endpoints
│   └── validators.py        # Input validation
├── tests/
│   ├── __init__.py
│   └── test_api.py          # Comprehensive test suite
├── .github/
│   └── workflows/
│       └── ci.yml           # CI/CD pipeline configuration
├── app.py                   # Application entry point
├── requirements.txt         # Python dependencies
├── Dockerfile              # Container image definition
├── docker-compose.yml      # Multi-container orchestration
├── .gitignore             # Git ignore rules
└── README.md              # This file
```

## Quick Start

### Prerequisites

- Python 3.9+ (for local development)
- Docker and Docker Compose (for containerized deployment)

### Local Development Setup

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd fluffy-train
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**:
   ```bash
   python app.py
   ```

5. **Access the API**:
   - Base URL: `http://localhost:5000`
   - Health Check: `http://localhost:5000/health`

### Docker Deployment

#### Using Docker Compose (Recommended)

```bash
# Build and start the application
docker-compose up -d

# View logs
docker-compose logs -f

# Stop the application
docker-compose down
```

#### Using Docker Directly

```bash
# Build the image
docker build -t task-management-api .

# Run the container
docker run -d -p 5000:5000 --name task-api task-management-api

# View logs
docker logs -f task-api

# Stop and remove
docker stop task-api && docker rm task-api
```

## API Documentation

### Base URL
```
http://localhost:5000
```

### Endpoints

#### 1. Health Check
Check if the API is running.

```http
GET /health
```

**Response** (200 OK):
```json
{
  "status": "healthy",
  "message": "Task Management API is running"
}
```

---

#### 2. Get All Tasks
Retrieve all tasks.

```http
GET /api/tasks
```

**Response** (200 OK):
```json
{
  "tasks": [
    {
      "id": 1,
      "title": "Complete project",
      "description": "Finish the task management API",
      "status": "in_progress",
      "created_at": "2025-12-03T10:30:00.123456",
      "updated_at": "2025-12-03T10:30:00.123456"
    }
  ],
  "count": 1
}
```

---

#### 3. Get Single Task
Retrieve a specific task by ID.

```http
GET /api/tasks/{task_id}
```

**Response** (200 OK):
```json
{
  "id": 1,
  "title": "Complete project",
  "description": "Finish the task management API",
  "status": "in_progress",
  "created_at": "2025-12-03T10:30:00.123456",
  "updated_at": "2025-12-03T10:30:00.123456"
}
```

**Response** (404 Not Found):
```json
{
  "error": "Task not found",
  "task_id": 999
}
```

---

#### 4. Create Task
Create a new task.

```http
POST /api/tasks
Content-Type: application/json

{
  "title": "New task",
  "description": "Task description (optional)",
  "status": "pending"
}
```

**Request Body**:
- `title` (string, required): Task title (max 200 characters)
- `description` (string, optional): Task description (max 1000 characters)
- `status` (string, optional): Task status - one of `pending`, `in_progress`, `completed` (default: `pending`)

**Response** (201 Created):
```json
{
  "id": 1,
  "title": "New task",
  "description": "Task description",
  "status": "pending",
  "created_at": "2025-12-03T10:30:00.123456",
  "updated_at": "2025-12-03T10:30:00.123456"
}
```

**Response** (400 Bad Request):
```json
{
  "error": "Field 'title' is required"
}
```

---

#### 5. Update Task
Update an existing task.

```http
PUT /api/tasks/{task_id}
Content-Type: application/json

{
  "title": "Updated title",
  "description": "Updated description",
  "status": "completed"
}
```

**Request Body** (at least one field required):
- `title` (string, optional): New task title
- `description` (string, optional): New task description
- `status` (string, optional): New task status

**Response** (200 OK):
```json
{
  "id": 1,
  "title": "Updated title",
  "description": "Updated description",
  "status": "completed",
  "created_at": "2025-12-03T10:30:00.123456",
  "updated_at": "2025-12-03T11:45:00.789012"
}
```

**Response** (404 Not Found):
```json
{
  "error": "Task not found",
  "task_id": 999
}
```

---

#### 6. Delete Task
Delete a task.

```http
DELETE /api/tasks/{task_id}
```

**Response** (200 OK):
```json
{
  "message": "Task deleted successfully",
  "task_id": 1
}
```

**Response** (404 Not Found):
```json
{
  "error": "Task not found",
  "task_id": 999
}
```

---

### Status Codes

- `200 OK`: Request successful
- `201 Created`: Resource created successfully
- `400 Bad Request`: Invalid request data
- `404 Not Found`: Resource not found
- `405 Method Not Allowed`: HTTP method not supported
- `500 Internal Server Error`: Server error

## Usage Examples

### Using cURL

**Create a task**:
```bash
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries", "description": "Milk, eggs, bread", "status": "pending"}'
```

**Get all tasks**:
```bash
curl http://localhost:5000/api/tasks
```

**Get a specific task**:
```bash
curl http://localhost:5000/api/tasks/1
```

**Update a task**:
```bash
curl -X PUT http://localhost:5000/api/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"status": "completed"}'
```

**Delete a task**:
```bash
curl -X DELETE http://localhost:5000/api/tasks/1
```

### Using Python requests

```python
import requests

BASE_URL = "http://localhost:5000"

# Create a task
response = requests.post(f"{BASE_URL}/api/tasks", json={
    "title": "Learn Python",
    "description": "Complete Flask tutorial",
    "status": "in_progress"
})
print(response.json())

# Get all tasks
response = requests.get(f"{BASE_URL}/api/tasks")
print(response.json())

# Update a task
response = requests.put(f"{BASE_URL}/api/tasks/1", json={
    "status": "completed"
})
print(response.json())

# Delete a task
response = requests.delete(f"{BASE_URL}/api/tasks/1")
print(response.json())
```

## Testing

The project includes comprehensive unit tests with high code coverage.

### Run Tests

```bash
# Run all tests
pytest

# Run tests with coverage report
pytest --cov=app --cov-report=term-missing

# Run tests with verbose output
pytest -v

# Run specific test file
pytest tests/test_api.py

# Run specific test class
pytest tests/test_api.py::TestCreateTask

# Run specific test
pytest tests/test_api.py::TestCreateTask::test_create_task_minimal
```

### Test Coverage

The test suite covers:
- ✅ Health check endpoint
- ✅ CRUD operations (Create, Read, Update, Delete)
- ✅ Input validation (missing fields, invalid data types, length limits)
- ✅ Error handling (404, 400, 405 errors)
- ✅ Edge cases (empty data, nonexistent resources)
- ✅ Status validation
- ✅ JSON parsing errors

Current coverage: **~95%** of application code

## Development

### Code Organization

- **app/__init__.py**: Application factory pattern for creating Flask instances
- **app/models.py**: Data models (Task) and in-memory storage (TaskStore)
- **app/routes.py**: API route definitions and request handlers
- **app/validators.py**: Input validation logic
- **tests/test_api.py**: Comprehensive test suite

### Adding New Features

1. **Add new routes** in `app/routes.py`
2. **Add validation** in `app/validators.py` if needed
3. **Write tests** in `tests/test_api.py`
4. **Run tests** to ensure everything works
5. **Update documentation** in this README

### Best Practices Demonstrated

1. **Separation of Concerns**: Routes, models, and validation are separated
2. **Application Factory Pattern**: Clean app initialization
3. **Input Validation**: All user inputs are validated
4. **Error Handling**: Comprehensive error responses
5. **Testing**: High test coverage with meaningful tests
6. **Documentation**: Clear code comments and API documentation
7. **Docker**: Containerized for consistent deployment
8. **CI/CD**: Automated testing on every commit

## CI/CD Pipeline

The project uses GitHub Actions for continuous integration and deployment:

- **Automated Testing**: Runs on Python 3.9, 3.10, and 3.11
- **Code Quality**: Linting with flake8
- **Docker Build**: Validates Docker image builds
- **Coverage Reports**: Uploads to Codecov
- **Triggers**: Runs on push and pull requests to main/develop branches

View the workflow: `.github/workflows/ci.yml`

## Troubleshooting

### Port Already in Use

If port 5000 is already in use:

```bash
# Find the process using port 5000
lsof -i :5000  # macOS/Linux
netstat -ano | findstr :5000  # Windows

# Kill the process or use a different port
docker run -d -p 8080:5000 task-management-api
```

### Docker Build Issues

```bash
# Clean up Docker resources
docker system prune -a

# Rebuild without cache
docker-compose build --no-cache
```

### Permission Issues

```bash
# Make sure you have proper permissions
chmod +x app.py
```

## Future Enhancements

Potential improvements for production use:

- [ ] Add persistent database (PostgreSQL, MongoDB)
- [ ] Add user authentication and authorization
- [ ] Add pagination for task lists
- [ ] Add filtering and sorting options
- [ ] Add task due dates and priorities
- [ ] Add rate limiting
- [ ] Add API versioning
- [ ] Add OpenAPI/Swagger documentation
- [ ] Add logging and monitoring
- [ ] Add caching layer (Redis)

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Contact

Repository: [luisdel87/fluffy-train](https://github.com/luisdel87/fluffy-train)

---

**Built with ❤️ to demonstrate professional software development practices**
