"""
API routes for the Task Management API.
"""
from flask import Flask, request, jsonify
from app.models import task_store
from app.validators import validate_task_creation, validate_task_update


def register_routes(app: Flask):
    """Register all API routes with the Flask application."""
    
    @app.route('/health', methods=['GET'])
    def health_check():
        """
        Health check endpoint.
        
        Returns:
            JSON response with API status
        """
        return jsonify({
            "status": "healthy",
            "message": "Task Management API is running"
        }), 200
    
    @app.route('/api/tasks', methods=['GET'])
    def get_tasks():
        """
        Get all tasks.
        
        Returns:
            JSON response with list of all tasks
        """
        tasks = task_store.get_all()
        return jsonify({
            "tasks": [task.to_dict() for task in tasks],
            "count": len(tasks)
        }), 200
    
    @app.route('/api/tasks/<int:task_id>', methods=['GET'])
    def get_task(task_id):
        """
        Get a specific task by ID.
        
        Args:
            task_id: Task ID from URL path
        
        Returns:
            JSON response with task data or error message
        """
        task = task_store.get(task_id)
        if not task:
            return jsonify({
                "error": "Task not found",
                "task_id": task_id
            }), 404
        
        return jsonify(task.to_dict()), 200
    
    @app.route('/api/tasks', methods=['POST'])
    def create_task():
        """
        Create a new task.
        
        Request Body:
            {
                "title": str (required),
                "description": str (optional),
                "status": str (optional, default: "pending")
            }
        
        Returns:
            JSON response with created task data
        """
        try:
            data = request.get_json()
        except Exception:
            return jsonify({
                "error": "Invalid JSON in request body"
            }), 400
        
        # Validate input
        is_valid, error_message = validate_task_creation(data)
        if not is_valid:
            return jsonify({"error": error_message}), 400
        
        # Create task
        task = task_store.create(
            title=data["title"].strip(),
            description=data.get("description", "").strip(),
            status=data.get("status", "pending")
        )
        
        return jsonify(task.to_dict()), 201
    
    @app.route('/api/tasks/<int:task_id>', methods=['PUT'])
    def update_task(task_id):
        """
        Update an existing task.
        
        Args:
            task_id: Task ID from URL path
        
        Request Body:
            {
                "title": str (optional),
                "description": str (optional),
                "status": str (optional)
            }
        
        Returns:
            JSON response with updated task data or error message
        """
        # Check if task exists
        task = task_store.get(task_id)
        if not task:
            return jsonify({
                "error": "Task not found",
                "task_id": task_id
            }), 404
        
        try:
            data = request.get_json()
        except Exception:
            return jsonify({
                "error": "Invalid JSON in request body"
            }), 400
        
        # Validate input
        is_valid, error_message = validate_task_update(data)
        if not is_valid:
            return jsonify({"error": error_message}), 400
        
        # Prepare update data
        update_data = {}
        if "title" in data:
            update_data["title"] = data["title"].strip()
        if "description" in data:
            update_data["description"] = data["description"].strip()
        if "status" in data:
            update_data["status"] = data["status"]
        
        # Update task
        task_store.update(task_id, **update_data)
        
        return jsonify(task.to_dict()), 200
    
    @app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
    def delete_task(task_id):
        """
        Delete a task.
        
        Args:
            task_id: Task ID from URL path
        
        Returns:
            JSON response confirming deletion or error message
        """
        deleted = task_store.delete(task_id)
        if not deleted:
            return jsonify({
                "error": "Task not found",
                "task_id": task_id
            }), 404
        
        return jsonify({
            "message": "Task deleted successfully",
            "task_id": task_id
        }), 200
    
    @app.errorhandler(404)
    def not_found(error):
        """Handle 404 errors."""
        return jsonify({
            "error": "Endpoint not found",
            "message": "The requested URL was not found on the server"
        }), 404
    
    @app.errorhandler(405)
    def method_not_allowed(error):
        """Handle 405 errors."""
        return jsonify({
            "error": "Method not allowed",
            "message": "The method is not allowed for the requested URL"
        }), 405
    
    @app.errorhandler(500)
    def internal_error(error):
        """Handle 500 errors."""
        return jsonify({
            "error": "Internal server error",
            "message": "An unexpected error occurred"
        }), 500
