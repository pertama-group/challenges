"""
Weather API Service for High-Availability Challenge

A simple API service that calls an external weather API.
Your task is to make this resilient with circuit breakers, health checks, etc.
"""

from flask import Flask, jsonify, request
import os
import requests

app = Flask(__name__)

# External weather API URL (mock service)
WEATHER_API_URL = os.environ.get('WEATHER_API_URL', 'http://localhost:8081/weather')


@app.route('/')
def home():
    """Root endpoint"""
    return jsonify({
        "service": "Weather API",
        "version": "1.0.0",
        "status": "running"
    })


@app.route('/weather')
def get_weather():
    """
    Get weather data for a city

    Query params:
        city (str): City name (e.g., 'singapore', 'kuala-lumpur')

    Returns:
        Weather data from external API

    TODO: Add circuit breaker to handle external API failures gracefully
    """
    city = request.args.get('city', 'singapore')

    try:
        # Call external weather API
        response = requests.get(
            f"{WEATHER_API_URL}",
            params={"city": city},
            timeout=5
        )
        response.raise_for_status()

        return jsonify(response.json())

    except requests.exceptions.Timeout:
        return jsonify({"error": "Weather service timeout"}), 504

    except requests.exceptions.RequestException as e:
        return jsonify({"error": "Weather service unavailable"}), 503


# TODO: Add health check endpoints
# /health/liveness - Returns 200 if app is running
# /health/readiness - Returns 200 if ready to serve traffic (weather API reachable)
# /health/startup - Returns 200 after initialization complete

# TODO: Add /metrics endpoint for Prometheus (request rate, error rate, duration)

# TODO: Implement graceful shutdown (handle SIGTERM)


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)
