"""
Task Management API - A demonstration REST API application.
"""
from flask import Flask
from app.routes import register_routes


def create_app():
    """
    Application factory pattern for creating Flask app instances.
    
    Returns:
        Flask: Configured Flask application instance
    """
    app = Flask(__name__)
    app.config['JSON_SORT_KEYS'] = False
    
    # Register API routes
    register_routes(app)
    
    return app
