#!/bin/bash
#
# Test Zero-Downtime Deployment
#
# This script tests your rolling update strategy.

set -e

API_URL=${API_URL:-"http://localhost:8080"}

echo "Testing Zero-Downtime Deployment..."
echo "API URL: $API_URL"
echo ""

# Function to check API availability
check_api() {
    local url=$1
    response=$(curl -s -o /dev/null -w "%{http_code}" "$url" 2>/dev/null || echo "000")
    echo "$response"
}

echo "1. Initial health check"
echo "----------------------"
status=$(check_api "$API_URL/health/readiness")
if [ "$status" = "200" ]; then
    echo "✓ API is healthy (200)"
else
    echo "✗ API is not ready ($status)"
    exit 1
fi
echo ""

echo "2. Starting continuous traffic (background)"
echo "-------------------------------------------"

# Background process to generate continuous traffic
traffic_log="/tmp/deployment-test-traffic.log"
> "$traffic_log"  # Clear log file

(
    echo "Generating traffic... (logging to $traffic_log)"
    for i in {1..60}; do
        status=$(check_api "$API_URL/weather?city=singapore")
        timestamp=$(date +"%H:%M:%S")

        if [ "$status" = "200" ]; then
            echo "$timestamp - SUCCESS ($status)" >> "$traffic_log"
        else
            echo "$timestamp - FAILURE ($status)" >> "$traffic_log"
        fi

        sleep 1
    done
) &
traffic_pid=$!

echo "Traffic generator PID: $traffic_pid"
echo ""

# TODO: Implement actual deployment testing
# This is where you would:
# 1. Update the application (new version)
# 2. Trigger rolling update (e.g., docker-compose up -d --no-deps --scale api=2)
# 3. Wait for new instances to be ready
# 4. Remove old instances
# 5. Verify traffic continues without errors

echo "3. Simulating deployment (TODO: implement actual deployment)"
echo "------------------------------------------------------------"
echo "In a real test, you would:"
echo "  - Build new version of the service"
echo "  - Start new instances"
echo "  - Wait for health checks to pass"
echo "  - Stop old instances"
echo ""
echo "For now, just waiting 30 seconds to collect traffic data..."
sleep 30

echo "4. Stopping traffic generator"
echo "-----------------------------"
kill $traffic_pid 2>/dev/null || true
wait $traffic_pid 2>/dev/null || true
echo ""

echo "5. Analyzing results"
echo "--------------------"
total_requests=$(wc -l < "$traffic_log")
successful_requests=$(grep "SUCCESS" "$traffic_log" | wc -l)
failed_requests=$(grep "FAILURE" "$traffic_log" | wc -l)

success_rate=$(echo "scale=2; $successful_requests * 100 / $total_requests" | bc)

echo "Total requests: $total_requests"
echo "Successful: $successful_requests"
echo "Failed: $failed_requests"
echo "Success rate: $success_rate%"
echo ""

if [ "$failed_requests" -eq 0 ]; then
    echo "✓ Zero-downtime deployment successful!"
else
    echo "⚠ Some requests failed during deployment"
    echo "  (this is expected if you haven't implemented rolling updates yet)"
fi

echo ""
echo "Deployment Test Complete!"
echo "Full traffic log: $traffic_log"
