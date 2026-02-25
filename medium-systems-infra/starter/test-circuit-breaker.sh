#!/bin/bash
#
# Test Circuit Breaker Implementation
#
# This script simulates external API failures and tests your circuit breaker.

set -e

API_URL=${API_URL:-"http://localhost:8080"}
WEATHER_API_URL=${WEATHER_API_URL:-"http://localhost:8081"}

echo "Testing Circuit Breaker..."
echo "API URL: $API_URL"
echo ""

# Function to make request and show result
test_request() {
    local city=$1
    echo -n "Request to /weather?city=$city: "

    response=$(curl -s -w "\n%{http_code}" "$API_URL/weather?city=$city" || echo "FAILED\n000")
    http_code=$(echo "$response" | tail -n1)
    body=$(echo "$response" | head -n-1)

    if [ "$http_code" = "200" ]; then
        echo "✓ Success (200)"
    elif [ "$http_code" = "503" ]; then
        echo "⚠ Circuit Open (503) - using fallback"
    elif [ "$http_code" = "504" ]; then
        echo "✗ Timeout (504)"
    else
        echo "✗ Failed ($http_code)"
    fi
}

echo "1. Normal operation (weather API healthy)"
echo "----------------------------------------"
for i in {1..3}; do
    test_request "singapore"
done
echo ""

echo "2. Triggering failures (weather API unhealthy)"
echo "----------------------------------------------"
echo "Setting weather API failure rate to 100%..."

# TODO: Add command to set failure rate on weather API
# Example: curl -X POST "$WEATHER_API_URL/admin/failure-rate" -d '{"rate": 1.0}'

echo ""
echo "Making requests (should trigger circuit breaker after N failures):"
for i in {1..10}; do
    test_request "singapore"
    sleep 0.5
done
echo ""

echo "3. Circuit should be OPEN now (fast-failing)"
echo "---------------------------------------------"
for i in {1..3}; do
    test_request "singapore"
    sleep 0.5
done
echo ""

echo "4. Waiting for circuit to try half-open..."
echo "-------------------------------------------"
sleep 5

echo "5. Recovery (weather API healthy again)"
echo "----------------------------------------"
echo "Setting weather API failure rate to 0%..."

# TODO: Add command to reset failure rate
# Example: curl -X POST "$WEATHER_API_URL/admin/failure-rate" -d '{"rate": 0.0}'

echo ""
echo "Making requests (circuit should close after successful test):"
for i in {1..5}; do
    test_request "singapore"
    sleep 1
done
echo ""

echo "Circuit Breaker Test Complete!"
