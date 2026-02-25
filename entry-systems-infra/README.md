# Entry Challenge: Container Deployment

**Estimated time:** 3-4 hours
**Track:** Systems Infrastructure
**Difficulty:** Entry-level

## Overview

Containerize a simple web application and set up a deployment environment with proper health checks, logging, and configuration management.

## Requirements

### 1. Application Containerization

Create a Dockerfile for the provided web application (simple API server in `starter/`):

- Use multi-stage build to minimize image size
- Run as non-root user
- Properly handle signals for graceful shutdown
- Include only necessary files (use .dockerignore)

### 2. Health Checks

Implement health check endpoints and Docker health checks:

- `/health/liveness` - Returns 200 if app is running
- `/health/readiness` - Returns 200 if app can serve traffic (e.g., DB connected)
- Configure Docker HEALTHCHECK in Dockerfile
- Document expected behavior and response format

### 3. Logging

Set up structured logging:

- JSON format with timestamp, level, message, context
- Log to stdout (Docker best practice)
- Include request logging (method, path, status, duration)
- Different log levels: INFO, WARN, ERROR

### 4. Configuration

Make the app configurable via environment variables:

- Port (default: 8080)
- Log level (default: INFO)
- Database connection string (if applicable)
- Any other relevant settings

### 5. Docker Compose Setup

Create `docker-compose.yml` with:

- Web application service
- Health check configuration
- Volume mounts for logs (optional)
- Network configuration
- Environment variables

### 6. Documentation

Provide clear instructions for:

- Building the image
- Running locally with Docker
- Running with Docker Compose
- Viewing logs
- Testing health endpoints

## Starter Code

The `starter/` directory includes:
- Simple web application (Python Flask or Node.js Express)
- Basic API with a few endpoints
- Sample configuration file

You may modify the application code as needed.

## Evaluation Criteria

We'll assess:

- **Dockerfile quality:** Multi-stage build, security best practices, efficient layering
- **Health checks:** Proper implementation and Docker integration
- **Logging:** Structured format, appropriate detail level
- **Configuration:** Proper use of environment variables
- **Docker Compose:** Correct service definitions and networking
- **Documentation:** Clear, complete setup instructions

## Deliverables

1. **Dockerfile** with multi-stage build
2. **docker-compose.yml** with complete configuration
3. **.dockerignore** to exclude unnecessary files
4. **README.md** with setup and usage instructions
5. **Approach memo** (see template below)

## Approach Memo Template

Create `APPROACH.md` in this directory:

```markdown
# Approach Memo: Container Deployment

## Technology Choices

**Base image:** [Your choice and why]
**Logging library:** [Your choice and why]
**Key decisions:** [Any significant technical choices]

## Design Decisions

### Dockerfile Structure
[Explain your multi-stage build approach]

### Health Check Strategy
[Describe liveness vs readiness implementation]

### Logging Approach
[Explain structured logging setup]

## Security Considerations

[Discuss security measures taken]

## Trade-offs

[Discuss 2-3 trade-offs you made and why]

## Production Considerations

[What would you add/change for production use?]

## Time Spent

Approximately [X] hours

## Challenges Encountered

[Any interesting problems you solved]
```

## Testing Your Solution

Before submitting, verify:

```bash
# Build image
docker build -t product-api .

# Run container
docker run -p 8080:8080 product-api

# Test health endpoints
curl http://localhost:8080/health/liveness
curl http://localhost:8080/health/readiness

# Check logs (should be JSON)
docker logs [container-id]

# Test with Docker Compose
docker-compose up
```

## Submission

1. Commit your final code (commit hash needed for application)
2. Ensure `APPROACH.md` is complete
3. Submit via application form with:
   - Repository URL
   - Commit hash
   - Brief summary (2-3 sentences)

## Questions?

Document assumptions in your approach memo. For clarifications, email: careers@pertamapartners.com

---

Good luck! We're excited to see your solution.
