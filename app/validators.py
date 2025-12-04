"""
Input validation utilities for the Task Management API.
"""
from typing import Tuple, Optional


VALID_STATUSES = {"pending", "in_progress", "completed"}


def validate_task_creation(data: dict) -> Tuple[bool, Optional[str]]:
    """
    Validate task creation data.
    
    Args:
        data: Dictionary containing task data
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not data:
        return False, "Request body is required"
    
    # Title is required
    if "title" not in data:
        return False, "Field 'title' is required"
    
    title = data.get("title")
    if not isinstance(title, str):
        return False, "Field 'title' must be a string"
    
    if not title or not title.strip():
        return False, "Field 'title' cannot be empty"
    
    if len(title) > 200:
        return False, "Field 'title' must be 200 characters or less"
    
    # Description is optional but must be a string if provided
    description = data.get("description", "")
    if not isinstance(description, str):
        return False, "Field 'description' must be a string"
    
    if len(description) > 1000:
        return False, "Field 'description' must be 1000 characters or less"
    
    # Status is optional but must be valid if provided
    status = data.get("status", "pending")
    if not isinstance(status, str):
        return False, "Field 'status' must be a string"
    
    if status not in VALID_STATUSES:
        return False, f"Field 'status' must be one of: {', '.join(VALID_STATUSES)}"
    
    return True, None


def validate_task_update(data: dict) -> Tuple[bool, Optional[str]]:
    """
    Validate task update data.
    
    Args:
        data: Dictionary containing task update data
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not data:
        return False, "Request body is required"
    
    # At least one field must be provided
    valid_fields = {"title", "description", "status"}
    provided_fields = set(data.keys())
    
    if not provided_fields.intersection(valid_fields):
        return False, f"At least one field required: {', '.join(valid_fields)}"
    
    # Validate title if provided
    if "title" in data:
        title = data["title"]
        if not isinstance(title, str):
            return False, "Field 'title' must be a string"
        if not title or not title.strip():
            return False, "Field 'title' cannot be empty"
        if len(title) > 200:
            return False, "Field 'title' must be 200 characters or less"
    
    # Validate description if provided
    if "description" in data:
        description = data["description"]
        if not isinstance(description, str):
            return False, "Field 'description' must be a string"
        if len(description) > 1000:
            return False, "Field 'description' must be 1000 characters or less"
    
    # Validate status if provided
    if "status" in data:
        status = data["status"]
        if not isinstance(status, str):
            return False, "Field 'status' must be a string"
        if status not in VALID_STATUSES:
            return False, f"Field 'status' must be one of: {', '.join(VALID_STATUSES)}"
    
    return True, None
