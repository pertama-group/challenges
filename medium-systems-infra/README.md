# Medium Challenge: High-Availability Service

**Estimated time:** 6-8 hours
**Track:** Systems Infrastructure
**Difficulty:** Medium

## Overview

Build a resilient service deployment with zero-downtime updates, circuit breakers for downstream dependencies, and comprehensive observability. The service should handle failures gracefully and provide operators with the information needed to diagnose issues quickly.

## Business Context

You're deploying a critical API service that:
- Serves 1000 req/sec during peak hours
- Has 99.9% uptime SLA (max 8.76 hours downtime/year)
- Calls external APIs that sometimes fail
- Requires updates 2-3 times per week

Downtime = lost revenue. Slow responses = user churn. Operators need to diagnose and resolve incidents quickly.

## Requirements

### 1. Service Implementation

Build a simple API service (provided in `starter/`) with:

- **Health endpoints:**
  - `/health/liveness` - Returns 200 if app is running
  - `/health/readiness` - Returns 200 if ready to serve traffic
  - `/health/startup` - Returns 200 after initialization complete

- **Business endpoint:**
  - `GET /weather?city=singapore` - Calls external weather API and returns data
  - Should handle external API failures gracefully

- **Graceful shutdown:**
  - Handle SIGTERM signal
  - Stop accepting new requests
  - Complete in-flight requests (max 30s)
  - Clean up resources

### 2. Resilience Patterns

Implement circuit breaker for external weather API:

- **Closed state:** Normal operation
- **Open state:** After N failures, stop calling API for X seconds
- **Half-open state:** Try one request to test recovery
- Return cached/fallback data when circuit is open
- Expose circuit state via metrics

### 3. Load Balancing & Deployment

Configure deployment with:

- **Load balancer** (nginx or similar)
  - Health check integration
  - Load distribution strategy
  - Timeout configuration

- **Rolling updates:**
  - Zero-downtime deployment strategy
  - Demonstrate update procedure
  - Document rollback process

### 4. Observability

Implement comprehensive observability:

- **Metrics** (Prometheus format at `/metrics`):
  - Request rate, error rate, duration (RED metrics)
  - Circuit breaker state
  - Health check status
  - Custom business metrics

- **Logs** (structured JSON):
  - Request/response logging
  - Error logging with context
  - Circuit breaker state changes
  - Startup/shutdown events

- **Alerting rules:**
  - High error rate (>5% for 5min)
  - Circuit breaker open for >10min
  - Service down
  - Response time p99 > 1s

### 5. Failure Scenarios

Create a test suite that demonstrates resilience:

- External API timeout
- External API returning errors
- Service under load (concurrent requests)
- Deployment (rolling update)
- Instance failure (kill random instance)

### 6. Runbook

Create an operator runbook (`RUNBOOK.md`) covering:

- How to deploy updates
- How to check service health
- How to investigate incidents
- How to rollback deployments
- Common failure scenarios and resolution steps

## Evaluation Criteria

We'll assess:

- **High availability:** Zero-downtime deployment, graceful failure handling
- **Resilience:** Circuit breaker implementation, fallback behavior
- **Observability:** Comprehensive metrics, useful logs, actionable alerts
- **Operational documentation:** Clear runbook with specific procedures
- **Testing:** Demonstrates behavior under failure conditions

## Deliverables

1. **Service code** with health checks and circuit breaker
2. **Infrastructure config:**
   - Dockerfile
   - docker-compose.yml (multi-instance setup)
   - Load balancer configuration
3. **Observability setup:**
   - Prometheus metrics
   - Alert rules
   - Log configuration
4. **RUNBOOK.md** with operational procedures
5. **Test suite** demonstrating failure scenarios
6. **README.md** with setup and testing instructions
7. **Approach memo** (see template below)

## Approach Memo Template

Create `APPROACH.md` in this directory:

```markdown
# Approach Memo: High-Availability Service

## Technology Choices

**Load balancer:** [Your choice and why]
**Circuit breaker library:** [Your choice and why]
**Metrics format:** [Your choice and why]

## Design Decisions

### High Availability Strategy
[Explain your approach to zero-downtime updates]

### Circuit Breaker Implementation
[Describe state machine and thresholds]

### Observability Approach
[Explain metrics, logs, alerts strategy]

## Failure Scenarios

[Describe how your system handles each failure mode]

### Test Results
[Summarize failure scenario test outcomes]

## Trade-offs

[Discuss key trade-offs made]

## Production Considerations

[What would you add for production?]

### Scaling Strategy
[How would this handle 10x traffic?]

### Cost Optimization
[Ideas for reducing infrastructure cost]

## Time Spent

Approximately [X] hours

## Challenges Encountered

[Interesting problems and solutions]
```

## Testing Your Solution

Verify all requirements:

```bash
# Start services
docker-compose up

# Test health checks
curl http://localhost/health/liveness
curl http://localhost/health/readiness

# Test business endpoint
curl http://localhost/weather?city=singapore

# Check metrics
curl http://localhost/metrics

# Test circuit breaker (simulate external API failure)
./test-circuit-breaker.sh

# Test rolling update
./test-deployment.sh

# Test instance failure
docker-compose kill api-1
# Verify requests still work
```

## Sample Data & Helpers

`starter/` includes:
- Basic service implementation
- Mock external weather API
- Test scripts for failure scenarios
- Sample docker-compose configuration

## Submission

1. Commit your final code (commit hash needed for application)
2. Ensure all documentation is complete
3. Include test results demonstrating resilience
4. Submit via application form with:
   - Repository URL
   - Commit hash
   - Brief summary highlighting key design decisions

## Questions?

Document assumptions in your approach memo. For clarifications, email: careers@pertamapartners.com

---

Good luck! This challenge tests real-world SRE/DevOps skills.
