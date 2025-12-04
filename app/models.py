"""
Data models for the Task Management API.
"""
from datetime import datetime
from typing import Dict, List, Optional


class Task:
    """
    Represents a task in the task management system.
    
    Attributes:
        id (int): Unique identifier for the task
        title (str): Task title
        description (str): Task description
        status (str): Current status (pending, in_progress, completed)
        created_at (str): ISO formatted creation timestamp
        updated_at (str): ISO formatted last update timestamp
    """
    
    def __init__(self, id: int, title: str, description: str = "", 
                 status: str = "pending"):
        self.id = id
        self.title = title
        self.description = description
        self.status = status
        self.created_at = datetime.utcnow().isoformat()
        self.updated_at = self.created_at
    
    def to_dict(self) -> Dict:
        """Convert task to dictionary representation."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "created_at": self.created_at,
            "updated_at": self.updated_at
        }
    
    def update(self, title: Optional[str] = None, 
               description: Optional[str] = None, 
               status: Optional[str] = None):
        """
        Update task fields.
        
        Args:
            title: New title (optional)
            description: New description (optional)
            status: New status (optional)
        """
        if title is not None:
            self.title = title
        if description is not None:
            self.description = description
        if status is not None:
            self.status = status
        self.updated_at = datetime.utcnow().isoformat()


class TaskStore:
    """
    In-memory storage for tasks.
    In a production application, this would be replaced with a database.
    """
    
    def __init__(self):
        self._tasks: Dict[int, Task] = {}
        self._next_id = 1
    
    def create(self, title: str, description: str = "", 
               status: str = "pending") -> Task:
        """Create a new task."""
        task = Task(self._next_id, title, description, status)
        self._tasks[task.id] = task
        self._next_id += 1
        return task
    
    def get(self, task_id: int) -> Optional[Task]:
        """Get a task by ID."""
        return self._tasks.get(task_id)
    
    def get_all(self) -> List[Task]:
        """Get all tasks."""
        return list(self._tasks.values())
    
    def update(self, task_id: int, **kwargs) -> Optional[Task]:
        """Update a task by ID."""
        task = self.get(task_id)
        if task:
            task.update(**kwargs)
        return task
    
    def delete(self, task_id: int) -> bool:
        """Delete a task by ID. Returns True if deleted, False if not found."""
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False
    
    def clear(self):
        """Clear all tasks (useful for testing)."""
        self._tasks.clear()
        self._next_id = 1


# Global task store instance
task_store = TaskStore()
