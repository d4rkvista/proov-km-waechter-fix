# km_wachter.py
# KM-Waechter decides when a Vossberg Mobility car needs a service.

SERVICE_INTERVAL_KM = 15000
WARN_AT_PERCENT = 80


def wear_percent(km_since_service, interval):
    if interval <= 0:
        raise ValueError("interval must be positive")
    return (km_since_service / interval) * 100


def needs_service(car):
    if not isinstance(car, dict):
        return False

    last_service_km = car.get("last_service_km")
    if last_service_km is None:
        return False

    odometer = car.get("odometer", 0)
    km_since = max(0, odometer - last_service_km)
    pct = wear_percent(km_since, SERVICE_INTERVAL_KM)
    return pct >= WARN_AT_PERCENT


def check_fleet(fleet):
    flagged = []
    for car in fleet:
        if needs_service(car):
            flagged.append(car["id"])
            print(f"SERVICE DUE: {car['id']}")
    return flagged
