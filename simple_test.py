"""
Simple quick test for Bus Detection Algorithm
Minimal script for quick testing
"""

from bus_detection import BusDetectionAlgorithm


def main():
    print("\n" + "=" * 60)
    print("BUS DETECTION ALGORITHM - SIMPLE TEST")
    print("=" * 60)
    
    # Initialize the algorithm
    detector = BusDetectionAlgorithm(max_distance_km=0.5)
    
    # Your passenger location
    passenger_lat = 14.5500
    passenger_lon = 121.0300
    
    # Your bus data
    buses = [
        {
            'id': 1,
            'name': 'Bus 101',
            'route': 'EDSA-Cubao',
            'lat': 14.5450,
            'lon': 121.0300,
            'heading': 0  # 0=North, 90=East, 180=South, 270=West
        },
        {
            'id': 2,
            'name': 'Bus 202',
            'route': 'Alabang-Makati',
            'lat': 14.5550,
            'lon': 121.0300,
            'heading': 0
        },
        {
            'id': 3,
            'name': 'Bus 303',
            'route': 'Ortigas-BGC',
            'lat': 14.5500,
            'lon': 121.0250,
            'heading': 90
        }
    ]
    
    # Find relevant buses
    relevant = detector.find_relevant_buses(buses, passenger_lat, passenger_lon)
    
    # Print results
    print(f"\n📍 Passenger at: ({passenger_lat}, {passenger_lon})")
    print(f"🚌 Total buses: {len(buses)}")
    print(f"✓ Relevant buses: {len(relevant)}\n")
    
    if relevant:
        print("=" * 60)
        print("BUSES TO SHOW TO USER:")
        print("=" * 60)
        for i, bus in enumerate(relevant, 1):
            print(f"\n{i}. {bus['name']} ({bus['route']})")
            print(f"   Distance: {bus['distance_m']}m")
            print(f"   Side: {bus['side']}")
            print(f"   Approaching: Yes")
    else:
        print("=" * 60)
        print("NO RELEVANT BUSES")
        print("=" * 60)
        print("\nReasons a bus might not be relevant:")
        print("- Too far away (> 500m)")
        print("- Moving away from passenger")
        print("- Already passed the passenger")
    
    print("\n" + "=" * 60)
    print()


if __name__ == '__main__':
    main()