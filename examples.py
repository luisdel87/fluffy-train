#!/usr/bin/env python3
"""
Example usage of the Task Management API using Python requests library.

This script demonstrates how to interact with the API programmatically.

Requirements:
    pip install requests

Usage:
    python examples.py
"""
import requests
import json
from typing import Dict, Any

# Configuration
BASE_URL = "http://localhost:5000"
API_BASE = f"{BASE_URL}/api"


def print_response(response: requests.Response, description: str):
    """Pretty print API response."""
    print(f"\n{'=' * 70}")
    print(f"📍 {description}")
    print(f"{'=' * 70}")
    print(f"Status Code: {response.status_code}")
    print(f"Response:")
    print(json.dumps(response.json(), indent=2))


def main():
    """Run example API interactions."""
    print("🚀 Task Management API - Example Usage")
    print("=" * 70)
    print(f"Base URL: {BASE_URL}")
    print()
    
    # 1. Health Check
    print("\n1️⃣  Health Check")
    response = requests.get(f"{BASE_URL}/health")
    print_response(response, "GET /health")
    
    # 2. Create Tasks
    print("\n2️⃣  Creating Tasks")
    
    task1_data = {
        "title": "Complete project documentation",
        "description": "Write comprehensive README and API docs",
        "status": "in_progress"
    }
    response = requests.post(f"{API_BASE}/tasks", json=task1_data)
    print_response(response, "POST /api/tasks (Task 1)")
    task1_id = response.json()["id"]
    
    task2_data = {
        "title": "Write unit tests",
        "description": "Achieve 90% code coverage",
        "status": "completed"
    }
    response = requests.post(f"{API_BASE}/tasks", json=task2_data)
    print_response(response, "POST /api/tasks (Task 2)")
    task2_id = response.json()["id"]
    
    task3_data = {
        "title": "Deploy to production",
        "status": "pending"
    }
    response = requests.post(f"{API_BASE}/tasks", json=task3_data)
    print_response(response, "POST /api/tasks (Task 3)")
    task3_id = response.json()["id"]
    
    # 3. Get All Tasks
    print("\n3️⃣  Retrieving All Tasks")
    response = requests.get(f"{API_BASE}/tasks")
    print_response(response, "GET /api/tasks")
    
    # 4. Get Single Task
    print("\n4️⃣  Retrieving Single Task")
    response = requests.get(f"{API_BASE}/tasks/{task1_id}")
    print_response(response, f"GET /api/tasks/{task1_id}")
    
    # 5. Update Task
    print("\n5️⃣  Updating Task")
    update_data = {
        "status": "completed",
        "description": "Documentation completed with examples"
    }
    response = requests.put(f"{API_BASE}/tasks/{task1_id}", json=update_data)
    print_response(response, f"PUT /api/tasks/{task1_id}")
    
    # 6. Delete Task
    print("\n6️⃣  Deleting Task")
    response = requests.delete(f"{API_BASE}/tasks/{task3_id}")
    print_response(response, f"DELETE /api/tasks/{task3_id}")
    
    # 7. Verify Deletion
    print("\n7️⃣  Verifying Deletion")
    response = requests.get(f"{API_BASE}/tasks")
    print_response(response, "GET /api/tasks (after deletion)")
    
    # 8. Error Handling Examples
    print("\n8️⃣  Error Handling Examples")
    
    # Try to get non-existent task
    response = requests.get(f"{API_BASE}/tasks/999")
    print_response(response, "GET /api/tasks/999 (not found)")
    
    # Try to create task without title
    invalid_data = {"description": "Missing title"}
    response = requests.post(f"{API_BASE}/tasks", json=invalid_data)
    print_response(response, "POST /api/tasks (invalid data)")
    
    # Try to update with invalid status
    invalid_update = {"status": "invalid_status"}
    response = requests.put(f"{API_BASE}/tasks/{task1_id}", json=invalid_update)
    print_response(response, f"PUT /api/tasks/{task1_id} (invalid status)")
    
    print("\n" + "=" * 70)
    print("✅ Example usage complete!")
    print("=" * 70)


if __name__ == "__main__":
    try:
        main()
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Could not connect to the API server.")
        print("Please make sure the server is running:")
        print("  - Option 1: python app.py")
        print("  - Option 2: docker-compose up -d")
        print(f"\nExpected URL: {BASE_URL}")
    except Exception as e:
        print(f"\n❌ Error: {e}")
