"""
Name: KHALED MOHAMMAD SHERIF
Lane: AI / Data Science
Date: 18 October 2026
"""

def check_record(value, limit):
    """Return the difference, percentage and status."""
    difference = value - limit
    percent = value / limit * 100
    if percent >= 100:
        status = "OVER LIMIT"
    elif percent >= 90:
        status = "WARNING"
    else:
        status = "OK"
    return difference, percent, status


def print_report(label, value, limit, difference, percent, status):
    """Print one dataset report."""
    print("=" * 34)
    print("RECORD CHECK -", label)
    print("=" * 34)
    print("Loaded:", value)
    print("Expected:", limit)
    print("Difference:", difference)
    print("Percent:", percent)
    print("Status:", status)
    print("=" * 34)


records = [
    {"label": "survey_2026", "value": 87, "limit": 100},
    {"label": "weather_2026", "value": 95, "limit": 100},
    {"label": "sales_2026", "value": 120, "limit": 100},
]

for record in records:
    difference, percent, status = check_record(record["value"], record["limit"])
    print_report(record["label"], record["value"], record["limit"], difference, percent, status)
