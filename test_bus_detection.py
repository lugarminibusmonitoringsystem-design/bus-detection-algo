from bus_detection import BusDetectionAlgorithm

# -------------------------- ROUTES --------------------------

ROUTES = {
    "1": {
        "code": "ponte_roxas",
        "name": "Pontevedra → Roxas",
        "start": (11.480762, 122.834476),   # Pontevedra
        "end":   (11.583731, 122.762393),   # Roxas City
    },
    "2": {
        "code": "roxas_pontevedra",
        "name": "Roxas → Pontevedra",
        "start": (11.583731, 122.762393),   # Roxas City
        "end":   (11.480762, 122.834476),   # Pontevedra
    }
}

# -------------------------- MAIN SCRIPT --------------------------

def main():
    algorithm = BusDetectionAlgorithm()

    print("\n=== BUS DETECTION TEST TOOL ===")

    # ---- Passenger Input ----
    passenger_lat = float(input("\nPassenger Latitude: "))
    passenger_lon = float(input("Passenger Longitude: "))

    # ---- Bus Input ----
    bus_lat = float(input("\nBus Latitude: "))
    bus_lon = float(input("Bus Longitude: "))

    # ---- Select Route ----
    print("\nSelect Bus Route:")
    print("1. Pontevedra → Roxas")
    print("2. Roxas → Pontevedra")

    route_choice = input("Enter route number: ").strip()

    if route_choice not in ROUTES:
        print("Invalid route.")
        return

    route = ROUTES[route_choice]

    # ---- Auto-Compute Heading from Route ----
    start_lat, start_lon = route["start"]
    end_lat, end_lon = route["end"]

    heading = algorithm.calculate_bearing(start_lat, start_lon, end_lat, end_lon)

    # ---- Build Bus Data ----
    bus_data = {
        "id": 1,
        "lat": bus_lat,
        "lon": bus_lon,
        "heading": heading,
        "route": route["name"]
    }

    # ---- Analyze ----
    result = algorithm.analyze_bus(bus_data, passenger_lat, passenger_lon)

    # ---- Output ----
    print("\n=== RESULTS ===")
    print(f"Route: {route['name']}")
    print(f"Computed Heading: {heading:.2f}°")
    print(f"Distance: {result['distance_m']} meters")
    print(f"Side: {result['side']}")
    print(f"Approaching: {result['approaching']}")
    print(f"Relevant: {result['relevant']}")


if __name__ == "__main__":
    main()
