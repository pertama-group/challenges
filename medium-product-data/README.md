# Medium Challenge: Analytics Dashboard Backend

**Estimated time:** 6-8 hours
**Track:** Product Data
**Difficulty:** Medium

## Overview

Design and implement a backend system for an analytics dashboard that tracks user activity metrics over time. The system must support real-time data ingestion, efficient time-series queries, and flexible aggregations.

## Business Context

You're building the backend for an internal analytics dashboard used by product managers. They need to:

- Track daily/weekly/monthly active users
- Monitor feature adoption across customer segments
- Analyze trends over time (compare week-over-week, month-over-month)
- Filter by customer attributes (industry, size, region)

The system will ingest ~1M events per day and serve ~100 dashboard views per hour. Historical data: 2 years, expected growth: 50% YoY.

## Requirements

### 1. Data Model

Design a database schema optimized for time-series analytics:

- Support efficient querying by time range
- Enable grouping by customer attributes
- Allow flexible aggregation (sum, count, avg)
- Consider write performance for event ingestion

Provide your schema design with:
- Table definitions (DDL)
- Index strategy
- Partitioning approach (if applicable)
- Justification for design choices

### 2. Event Ingestion API

Build an endpoint to ingest user activity events:

```
POST /events
Body: {
  "event_type": "feature_used",
  "user_id": "user_123",
  "customer_id": "customer_abc",
  "timestamp": "2026-02-24T10:30:00Z",
  "properties": {
    "feature_name": "export_report",
    "duration_ms": 1500
  }
}
```

Requirements:
- Handle concurrent writes (at least 100 req/sec)
- Validate event schema
- Return appropriate status codes
- Handle duplicate events gracefully

### 3. Metrics Query API

Build endpoints to retrieve dashboard metrics:

```
GET /metrics/active-users
  Query params:
    - time_range: "7d" | "30d" | "90d"
    - granularity: "day" | "week" | "month"
    - customer_id (optional)
    - industry (optional)
  Response: Time-series data with user counts

GET /metrics/feature-adoption
  Query params:
    - feature_name (required)
    - time_range
    - group_by: "industry" | "customer_size"
  Response: Adoption rates by group

GET /metrics/trends
  Query params:
    - metric: "active_users" | "events_count"
    - time_range
    - comparison: "wow" | "mom" (week-over-week, month-over-month)
  Response: Current value + previous value + percent change
```

### 4. Query Optimization

Demonstrate query performance:

- Benchmark common dashboard queries
- Document query plans (EXPLAIN output)
- Identify and optimize slow queries
- Implement caching strategy for frequently accessed metrics

### 5. Testing

Include tests for:
- Event ingestion (valid/invalid payloads)
- Metric calculations (correctness)
- Query performance (basic benchmarks)
- Edge cases (empty results, date boundaries)

## Evaluation Criteria

We'll assess:

- **Schema design:** Appropriate for time-series workload, considers growth
- **Query efficiency:** Proper indexing, query optimization
- **API design:** RESTful conventions, clear response formats
- **Caching strategy:** Identifies cacheable metrics, implements sensibly
- **Code quality:** Organized, documented, testable
- **Performance analysis:** Benchmarks, bottleneck identification

## Deliverables

1. **Schema design document** (`SCHEMA.md`) with DDL and justification
2. **Working API** with all required endpoints
3. **Performance analysis** (`PERFORMANCE.md`) with benchmark results
4. **Tests** covering key scenarios
5. **README.md** with setup and usage instructions
6. **Approach memo** (see template below)

## Approach Memo Template

Create `APPROACH.md` in this directory:

```markdown
# Approach Memo: Analytics Dashboard Backend

## Technology Choices

**Database:** [Your choice and why]
**Framework:** [Your choice and why]
**Key libraries:** [List main dependencies]

## Schema Design

[Explain your time-series schema approach]

### Trade-offs
[Discuss write vs read optimization, normalization decisions]

## Query Optimization

[Describe optimization techniques used]

### Indexing Strategy
[Explain index choices]

### Caching Approach
[Describe what you cache and why]

## Performance Results

[Summarize benchmark findings]

### Bottlenecks Identified
[Key performance constraints]

### Future Improvements
[What you'd optimize next]

## Scale Considerations

[How would this handle 10x growth?]

## Time Spent

Approximately [X] hours

## Challenges Encountered

[Interesting problems and solutions]
```

## Sample Data

We've provided a script in `starter/` to generate realistic test data:
- 2 years of historical events
- 100 customers across 5 industries
- 10,000 unique users
- Various feature usage patterns

## Submission

1. Commit your final code (commit hash needed for application)
2. Ensure all documentation is complete
3. Include performance benchmark results
4. Submit via application form with:
   - Repository URL
   - Commit hash
   - Brief summary highlighting key design decisions

## Questions?

Document assumptions in your approach memo. For clarifications, email: careers@pertamapartners.com

---

Good luck! This challenge tests real-world data engineering skills.
