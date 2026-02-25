# Entry Challenge: Product Data Pipeline

**Estimated time:** 3-4 hours
**Track:** Product Data
**Difficulty:** Entry-level

## Overview

Build a data pipeline that ingests product catalog data from multiple sources, transforms it into a unified format, and exposes it through a REST API.

## Requirements

### 1. Data Ingestion

Implement ingestion from two sources (mock data provided in `starter/`):

- **CSV file** (`products.csv`): Product catalog with columns: `id`, `name`, `category`, `price`, `stock`, `supplier_id`
- **JSON API** (`suppliers.json`): Supplier data with fields: `id`, `name`, `country`, `rating`

### 2. Data Transformation

Transform and combine the data:

- Join products with supplier information
- Calculate derived fields:
  - `in_stock`: boolean (true if stock > 0)
  - `price_tier`: "budget" (< $50), "mid" ($50-$200), "premium" (> $200)
- Handle missing/invalid data gracefully:
  - Missing supplier: use "Unknown Supplier"
  - Invalid price: log warning and skip record
  - Negative stock: treat as 0

### 3. Data Storage

Store the transformed data in a database of your choice (SQLite is fine for this challenge).

Schema should support:
- Querying products by category
- Filtering by price range
- Searching by name (case-insensitive)

### 4. REST API

Build an API with these endpoints:

```
GET /products
  Query params:
    - category (optional)
    - min_price (optional)
    - max_price (optional)
    - in_stock (optional, boolean)
    - search (optional, searches name)
  Response: List of products with supplier info

GET /products/:id
  Response: Single product with full details

GET /health
  Response: API health status
```

### 5. Error Handling

- Return appropriate HTTP status codes (200, 400, 404, 500)
- Include helpful error messages in responses
- Log errors with context for debugging

## Starter Code

The `starter/` directory includes:
- Sample data files (`products.csv`, `suppliers.json`)
- Basic project structure template

You may use this as-is or start from scratch.

## Evaluation Criteria

We'll assess:

- **Correctness:** Does the pipeline produce expected output?
- **Code quality:** Readable, organized, follows language conventions
- **Error handling:** Graceful handling of edge cases and invalid data
- **API design:** RESTful conventions, appropriate status codes
- **Testing:** Basic tests covering happy paths
- **Documentation:** Clear setup and usage instructions

## Deliverables

1. **Working code** committed to your fork
2. **README.md** with:
   - Setup instructions
   - How to run the pipeline
   - How to test the API
   - Example API requests
3. **Approach memo** (see template below)
4. **Tests** (at least happy path coverage)

## Approach Memo Template

Create `APPROACH.md` in this directory:

```markdown
# Approach Memo: Product Data Pipeline

## Technology Choices

**Language/Framework:** [Your choice and why]
**Database:** [Your choice and why]
**Key libraries:** [List main dependencies]

## Design Decisions

### Data Pipeline
[Explain your ingestion and transformation approach]

### API Design
[Explain endpoint structure and response formats]

### Error Handling
[Describe your error handling strategy]

## Trade-offs

[Discuss 2-3 trade-offs you made and why]

## Production Considerations

[What would you add/change for production use?]

## Time Spent

Approximately [X] hours

## Challenges Encountered

[Any interesting problems you solved]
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
