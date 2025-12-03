"""
Unit tests for the Task Management API.
"""
import pytest
import json
from app import create_app
from app.models import task_store


@pytest.fixture
def client():
    """Create a test client for the Flask application."""
    app = create_app()
    app.config['TESTING'] = True
    
    with app.test_client() as client:
        # Clear task store before each test
        task_store.clear()
        yield client
        # Clear task store after each test
        task_store.clear()


class TestHealthCheck:
    """Tests for the health check endpoint."""
    
    def test_health_check(self, client):
        """Test that health check returns 200 OK."""
        response = client.get('/health')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data['status'] == 'healthy'
        assert 'message' in data


class TestGetTasks:
    """Tests for retrieving tasks."""
    
    def test_get_tasks_empty(self, client):
        """Test getting tasks when none exist."""
        response = client.get('/api/tasks')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data['count'] == 0
        assert data['tasks'] == []
    
    def test_get_tasks_with_data(self, client):
        """Test getting tasks when some exist."""
        # Create test tasks
        task_store.create("Task 1", "Description 1")
        task_store.create("Task 2", "Description 2")
        
        response = client.get('/api/tasks')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data['count'] == 2
        assert len(data['tasks']) == 2
        assert data['tasks'][0]['title'] == "Task 1"
        assert data['tasks'][1]['title'] == "Task 2"
    
    def test_get_single_task(self, client):
        """Test getting a specific task by ID."""
        task = task_store.create("Test Task", "Test Description")
        
        response = client.get(f'/api/tasks/{task.id}')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data['id'] == task.id
        assert data['title'] == "Test Task"
        assert data['description'] == "Test Description"
    
    def test_get_nonexistent_task(self, client):
        """Test getting a task that doesn't exist."""
        response = client.get('/api/tasks/999')
        assert response.status_code == 404
        
        data = json.loads(response.data)
        assert 'error' in data
        assert data['task_id'] == 999


class TestCreateTask:
    """Tests for creating tasks."""
    
    def test_create_task_minimal(self, client):
        """Test creating a task with only required fields."""
        response = client.post('/api/tasks',
                              data=json.dumps({"title": "New Task"}),
                              content_type='application/json')
        assert response.status_code == 201
        
        data = json.loads(response.data)
        assert data['title'] == "New Task"
        assert data['description'] == ""
        assert data['status'] == "pending"
        assert 'id' in data
        assert 'created_at' in data
        assert 'updated_at' in data
    
    def test_create_task_full(self, client):
        """Test creating a task with all fields."""
        task_data = {
            "title": "Complete Task",
            "description": "A detailed description",
            "status": "in_progress"
        }
        
        response = client.post('/api/tasks',
                              data=json.dumps(task_data),
                              content_type='application/json')
        assert response.status_code == 201
        
        data = json.loads(response.data)
        assert data['title'] == "Complete Task"
        assert data['description'] == "A detailed description"
        assert data['status'] == "in_progress"
    
    def test_create_task_missing_title(self, client):
        """Test creating a task without a title."""
        response = client.post('/api/tasks',
                              data=json.dumps({"description": "No title"}),
                              content_type='application/json')
        assert response.status_code == 400
        
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_create_task_empty_title(self, client):
        """Test creating a task with an empty title."""
        response = client.post('/api/tasks',
                              data=json.dumps({"title": "   "}),
                              content_type='application/json')
        assert response.status_code == 400
        
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_create_task_invalid_status(self, client):
        """Test creating a task with an invalid status."""
        response = client.post('/api/tasks',
                              data=json.dumps({
                                  "title": "Task",
                                  "status": "invalid_status"
                              }),
                              content_type='application/json')
        assert response.status_code == 400
        
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_create_task_invalid_json(self, client):
        """Test creating a task with invalid JSON."""
        response = client.post('/api/tasks',
                              data="not valid json",
                              content_type='application/json')
        assert response.status_code == 400
        
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_create_task_title_too_long(self, client):
        """Test creating a task with a title that's too long."""
        long_title = "x" * 201
        response = client.post('/api/tasks',
                              data=json.dumps({"title": long_title}),
                              content_type='application/json')
        assert response.status_code == 400
        
        data = json.loads(response.data)
        assert 'error' in data


class TestUpdateTask:
    """Tests for updating tasks."""
    
    def test_update_task_title(self, client):
        """Test updating a task's title."""
        task = task_store.create("Original Title", "Description")
        
        response = client.put(f'/api/tasks/{task.id}',
                             data=json.dumps({"title": "Updated Title"}),
                             content_type='application/json')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data['title'] == "Updated Title"
        assert data['description'] == "Description"
    
    def test_update_task_status(self, client):
        """Test updating a task's status."""
        task = task_store.create("Task", "Description")
        
        response = client.put(f'/api/tasks/{task.id}',
                             data=json.dumps({"status": "completed"}),
                             content_type='application/json')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data['status'] == "completed"
    
    def test_update_task_multiple_fields(self, client):
        """Test updating multiple fields at once."""
        task = task_store.create("Task", "Description")
        
        update_data = {
            "title": "New Title",
            "description": "New Description",
            "status": "in_progress"
        }
        
        response = client.put(f'/api/tasks/{task.id}',
                             data=json.dumps(update_data),
                             content_type='application/json')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data['title'] == "New Title"
        assert data['description'] == "New Description"
        assert data['status'] == "in_progress"
    
    def test_update_nonexistent_task(self, client):
        """Test updating a task that doesn't exist."""
        response = client.put('/api/tasks/999',
                             data=json.dumps({"title": "New Title"}),
                             content_type='application/json')
        assert response.status_code == 404
        
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_update_task_empty_data(self, client):
        """Test updating a task with no fields."""
        task = task_store.create("Task", "Description")
        
        response = client.put(f'/api/tasks/{task.id}',
                             data=json.dumps({}),
                             content_type='application/json')
        assert response.status_code == 400
        
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_update_task_invalid_status(self, client):
        """Test updating a task with an invalid status."""
        task = task_store.create("Task", "Description")
        
        response = client.put(f'/api/tasks/{task.id}',
                             data=json.dumps({"status": "invalid"}),
                             content_type='application/json')
        assert response.status_code == 400
        
        data = json.loads(response.data)
        assert 'error' in data


class TestDeleteTask:
    """Tests for deleting tasks."""
    
    def test_delete_task(self, client):
        """Test deleting an existing task."""
        task = task_store.create("Task to Delete", "Description")
        
        response = client.delete(f'/api/tasks/{task.id}')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert 'message' in data
        assert data['task_id'] == task.id
        
        # Verify task is deleted
        assert task_store.get(task.id) is None
    
    def test_delete_nonexistent_task(self, client):
        """Test deleting a task that doesn't exist."""
        response = client.delete('/api/tasks/999')
        assert response.status_code == 404
        
        data = json.loads(response.data)
        assert 'error' in data


class TestErrorHandlers:
    """Tests for error handlers."""
    
    def test_404_not_found(self, client):
        """Test 404 error handler."""
        response = client.get('/nonexistent/endpoint')
        assert response.status_code == 404
        
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_405_method_not_allowed(self, client):
        """Test 405 error handler."""
        response = client.patch('/api/tasks')
        assert response.status_code == 405
        
        data = json.loads(response.data)
        assert 'error' in data
