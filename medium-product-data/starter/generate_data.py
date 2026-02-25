"""
Test Data Generator for Analytics Dashboard Challenge

Generates realistic activity event data for testing your analytics backend.

Usage:
    python generate_data.py --output events.jsonl
"""

import json
import random
from datetime import datetime, timedelta
import argparse


# Configuration
INDUSTRIES = ["finance", "healthcare", "retail", "manufacturing", "technology"]
CUSTOMER_SIZES = ["small", "medium", "large", "enterprise"]
REGIONS = ["singapore", "malaysia", "thailand", "indonesia", "vietnam"]
FEATURES = [
    "export_report",
    "create_dashboard",
    "schedule_report",
    "share_dashboard",
    "custom_query",
    "data_export",
    "api_access",
    "team_collaboration"
]

# Generate customer dataset
def generate_customers(count=100):
    """Generate customer records"""
    customers = []
    for i in range(1, count + 1):
        customers.append({
            "customer_id": f"customer_{i:03d}",
            "name": f"Company {i}",
            "industry": random.choice(INDUSTRIES),
            "size": random.choice(CUSTOMER_SIZES),
            "region": random.choice(REGIONS),
            "joined_date": (datetime.now() - timedelta(days=random.randint(30, 730))).isoformat()
        })
    return customers


# Generate user dataset
def generate_users(customers, users_per_customer_range=(5, 200)):
    """Generate user records associated with customers"""
    users = []
    user_id = 1

    for customer in customers:
        num_users = random.randint(*users_per_customer_range)

        # Adjust user count based on company size
        size_multipliers = {"small": 0.3, "medium": 0.7, "large": 1.2, "enterprise": 2.0}
        num_users = int(num_users * size_multipliers.get(customer["size"], 1.0))

        for _ in range(num_users):
            users.append({
                "user_id": f"user_{user_id:05d}",
                "customer_id": customer["customer_id"],
                "role": random.choice(["admin", "analyst", "viewer", "editor"])
            })
            user_id += 1

    return users


# Generate activity events
def generate_events(users, customers, days=730, events_per_user_per_day=(0, 10)):
    """Generate activity event stream"""
    events = []
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)

    # Create customer lookup for industry/size
    customer_lookup = {c["customer_id"]: c for c in customers}

    # Feature usage patterns (some features are used more than others)
    feature_weights = {
        "export_report": 3.0,
        "create_dashboard": 2.5,
        "schedule_report": 1.5,
        "share_dashboard": 2.0,
        "custom_query": 1.8,
        "data_export": 2.2,
        "api_access": 1.0,
        "team_collaboration": 1.5
    }

    for user in users:
        customer = customer_lookup[user["customer_id"]]
        current_date = start_date

        while current_date <= end_date:
            # Weekday vs weekend pattern
            is_weekday = current_date.weekday() < 5
            base_events = events_per_user_per_day[1] if is_weekday else events_per_user_per_day[0]

            # Random number of events this day (Poisson-like distribution)
            num_events = max(0, int(random.gauss(base_events * 0.3, base_events * 0.2)))

            for _ in range(num_events):
                # Random time during business hours (8am - 6pm)
                hour = random.randint(8, 18)
                minute = random.randint(0, 59)
                second = random.randint(0, 59)

                event_time = current_date.replace(hour=hour, minute=minute, second=second)

                # Weighted random feature selection
                feature = random.choices(
                    list(feature_weights.keys()),
                    weights=list(feature_weights.values())
                )[0]

                # Duration varies by feature type
                base_duration = {
                    "export_report": 2500,
                    "create_dashboard": 5000,
                    "schedule_report": 1500,
                    "share_dashboard": 800,
                    "custom_query": 3000,
                    "data_export": 4000,
                    "api_access": 200,
                    "team_collaboration": 1200
                }.get(feature, 1000)

                duration_ms = int(random.gauss(base_duration, base_duration * 0.3))

                events.append({
                    "event_type": "feature_used",
                    "user_id": user["user_id"],
                    "customer_id": user["customer_id"],
                    "timestamp": event_time.isoformat() + "Z",
                    "properties": {
                        "feature_name": feature,
                        "duration_ms": max(100, duration_ms),
                        "user_role": user["role"],
                        "customer_industry": customer["industry"],
                        "customer_size": customer["size"],
                        "customer_region": customer["region"]
                    }
                })

            current_date += timedelta(days=1)

    # Sort events chronologically
    events.sort(key=lambda e: e["timestamp"])

    return events


def main():
    parser = argparse.ArgumentParser(description="Generate analytics test data")
    parser.add_argument("--output", default="events.jsonl", help="Output file path")
    parser.add_argument("--customers", type=int, default=100, help="Number of customers")
    parser.add_argument("--days", type=int, default=730, help="Days of historical data")
    args = parser.parse_args()

    print(f"Generating test data...")
    print(f"  Customers: {args.customers}")
    print(f"  Days of data: {args.days}")

    # Generate datasets
    customers = generate_customers(args.customers)
    print(f"  Generated {len(customers)} customers")

    users = generate_users(customers)
    print(f"  Generated {len(users)} users")

    events = generate_events(users, customers, days=args.days)
    print(f"  Generated {len(events):,} events")

    # Write to JSONL file
    with open(args.output, 'w') as f:
        for event in events:
            f.write(json.dumps(event) + '\n')

    print(f"\nData written to {args.output}")
    print(f"File size: {len(events):,} events")
    print(f"\nSample event:")
    print(json.dumps(events[0], indent=2))


if __name__ == "__main__":
    main()
