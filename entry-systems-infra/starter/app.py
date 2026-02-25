"""
Simple API Server for Container Deployment Challenge

This is a basic Flask API that you'll containerize and deploy.
Feel free to modify this code as needed for the challenge.
"""

from flask import Flask, jsonify
import os

app = Flask(__name__)

# In-memory data store for demonstration
ITEMS = [
    {"id": 1, "name": "Laptop", "category": "Electronics", "price": 999.99},
    {"id": 2, "name": "Mouse", "category": "Electronics", "price": 29.99},
    {"id": 3, "name": "Keyboard", "category": "Electronics", "price": 79.99},
    {"id": 4, "name": "Monitor", "category": "Electronics", "price": 299.99},
    {"id": 5, "name": "Desk", "category": "Furniture", "price": 399.99}
]


@app.route('/')
def home():
    """Root endpoint"""
    return jsonify({
        "service": "Product API",
        "version": "1.0.0",
        "status": "running"
    })


@app.route('/items')
def list_items():
    """List all items"""
    return jsonify({"items": ITEMS, "count": len(ITEMS)})


@app.route('/items/<int:item_id>')
def get_item(item_id):
    """Get a specific item by ID"""
    item = next((i for i in ITEMS if i['id'] == item_id), None)

    if item:
        return jsonify(item)
    else:
        return jsonify({"error": "Item not found"}), 404


# TODO: Add health check endpoints (/health/liveness and /health/readiness)
# TODO: Add structured logging
# TODO: Add proper error handling


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)
