# fleet_utils.py
# Shared helper functions for the fleet service.

MILES_PER_KM = 0.621371


def km_to_miles(km):
    return km * MILES_PER_KM


def format_number(value):
    return f"{value:.1f}"


def format_percent(value):
    return f"{value:.0f}%"


def mean(values):
    values = [v for v in values if v is not None]
    if not values:
        return 0
    return sum(values) / len(values)


def is_due(pct, threshold):
    return pct >= threshold


def parse_service_date(text):
    parts = text.split(".")
    if len(parts) != 3:
        return None
    day = int(parts[0])
    month = int(parts[1])
    year = int(parts[2])
    return (year, month, day)


def chunk_list(items, size):
    if size <= 0:
        return []

    chunks = []
    current = []
    for item in items:
        current.append(item)
        if len(current) == size:
            chunks.append(current)
            current = []
    if current:
        chunks.append(current)
    return chunks
