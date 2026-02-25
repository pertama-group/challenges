"""
Mock External Weather API

Simulates an external weather service with configurable failure rate.
Used to test circuit breaker and resilience patterns.

Usage:
    python mock_weather_api.py [--port 8081] [--failure-rate 0.0]
"""

from flask import Flask, jsonify, request
import os
import random
import argparse

app = Flask(__name__)

# Configure failure rate (0.0 = never fail, 1.0 = always fail)
FAILURE_RATE = float(os.environ.get('FAILURE_RATE', '0.0'))

# Mock weather data
WEATHER_DATA = {
    "singapore": {
        "city": "Singapore",
        "temperature_c": 28,
        "humidity": 75,
        "condition": "Partly Cloudy",
        "forecast": "Warm with afternoon showers"
    },
    "kuala-lumpur": {
        "city": "Kuala Lumpur",
        "temperature_c": 27,
        "humidity": 80,
        "condition": "Thunderstorms",
        "forecast": "Heavy rain expected"
    },
    "jakarta": {
        "city": "Jakarta",
        "temperature_c": 29,
        "humidity": 78,
        "condition": "Sunny",
        "forecast": "Hot and humid"
    },
    "bangkok": {
        "city": "Bangkok",
        "temperature_c": 30,
        "humidity": 72,
        "condition": "Clear",
        "forecast": "Very hot, stay hydrated"
    },
    "hanoi": {
        "city": "Hanoi",
        "temperature_c": 24,
        "humidity": 65,
        "condition": "Overcast",
        "forecast": "Cool and cloudy"
    }
}


@app.route('/weather')
def get_weather():
    """Get weather data with configurable failure simulation"""

    # Simulate random failures
    if random.random() < FAILURE_RATE:
        # Simulate different failure modes
        failure_type = random.choice(['500', 'timeout', '503'])

        if failure_type == '500':
            return jsonify({"error": "Internal server error"}), 500
        elif failure_type == 'timeout':
            # Simulate timeout (take longer than typical timeout threshold)
            import time
            time.sleep(10)
            return jsonify({"error": "Timeout"}), 504
        elif failure_type == '503':
            return jsonify({"error": "Service unavailable"}), 503

    # Normal response
    city = request.args.get('city', 'singapore').lower()

    if city in WEATHER_DATA:
        return jsonify(WEATHER_DATA[city])
    else:
        return jsonify({
            "error": "City not found",
            "available_cities": list(WEATHER_DATA.keys())
        }), 404


@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({"status": "ok"})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Mock Weather API")
    parser.add_argument('--port', type=int, default=8081, help='Port to listen on')
    parser.add_argument('--failure-rate', type=float, default=0.0,
                        help='Failure rate (0.0-1.0)')
    args = parser.parse_args()

    # Override env var if CLI arg provided
    if args.failure_rate > 0:
        FAILURE_RATE = args.failure_rate

    print(f"Starting Mock Weather API on port {args.port}")
    print(f"Failure rate: {FAILURE_RATE:.1%}")

    app.run(host='0.0.0.0', port=args.port)
