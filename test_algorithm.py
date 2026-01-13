"""
Test script for Bus Detection Algorithm
Comprehensive test suite with various scenarios
"""

from bus_detection import BusDetectionAlgorithm


def print_separator(title=""):
    """Print a separator line"""
    if title:
        print("\n" + "=" * 70)
        print(f" {title}")
        print("=" * 70)
    else:
        print("=" * 70)


def print_bus_info(bus, index=None):
    """Print formatted bus information"""
    prefix = f"{index}. " if index else ""
    status = "✓ RELEVANT" if bus['relevant'] else "✗ NOT RELEVANT"
    
    print(f"\n{prefix}{bus['name']} ({bus['route']}) - {status}")
    print(f"   Position: ({bus['lat']}, {bus['lon']})")
    print(f"   Heading: {bus['heading']}° (0=N, 90=E, 180=S, 270=W)")
    print(f"   Distance: {bus['distance_m']}m ({bus['distance_km']}km)")
    print(f"   Side: {bus['side']}")
    print(f"   Approaching: {'Yes ✓' if bus['approaching'] else 'No ✗'}")


def test_basic_scenario():
    """Test basic scenarios with buses in different positions"""
    print_separator("TEST 1: Basic Scenarios")
    
    # Initialize algorithm
    detector = BusDetectionAlgorithm(max_distance_km=0.5)
    
    # Passenger location (Metro Manila example)
    passenger_lat = 14.5500
    passenger_lon = 121.0300
    
    print(f"\n📍 Passenger Location: ({passenger_lat}, {passenger_lon})")
    print(f"🎯 Detection Radius: {detector.max_distance_km}km (500m)")
    
    # Test buses
    buses = [
        {
            'id': 1,
            'name': 'Bus 101',
            'route': 'EDSA-Cubao',
            'lat': 14.5450,  # South of passenger
            'lon': 121.0300,
            'heading': 0  # Heading North (toward passenger)
        },
        {
            'id': 2,
            'name': 'Bus 202',
            'route': 'Alabang-Makati',
            'lat': 14.5550,  # North of passenger
            'lon': 121.0300,
            'heading': 0  # Heading North (away from passenger)
        },
        {
            'id': 3,
            'name': 'Bus 303',
            'route': 'Ortigas-BGC',
            'lat': 14.5500,
            'lon': 121.0250,  # West of passenger
            'heading': 90  # Heading East (toward passenger)
        },
        {
            'id': 4,
            'name': 'Bus 404',
            'route': 'Quezon Ave',
            'lat': 14.5400,  # Too far (>1km)
            'lon': 121.0300,
            'heading': 0
        }
    ]
    
    # Analyze all buses
    relevant, all_analyzed = detector.get_all_buses_analysis(buses, passenger_lat, passenger_lon)
    
    print_separator("All Buses Analysis")
    for i, bus in enumerate(all_analyzed, 1):
        print_bus_info(bus, i)
    
    print_separator("Relevant Buses (Show to User)")
    if relevant:
        for i, bus in enumerate(relevant, 1):
            print(f"\n{i}. {bus['name']} ({bus['route']})")
            print(f"   📏 {bus['distance_m']}m away")
            print(f"   🧭 On your {bus['side']}")
    else:
        print("\n❌ No relevant buses found nearby")


def test_side_detection():
    """Test side detection in all directions"""
    print_separator("TEST 2: Side Detection")
    
    detector = BusDetectionAlgorithm(max_distance_km=1.0)
    
    passenger_lat = 14.5500
    passenger_lon = 121.0300
    
    print(f"\n📍 Passenger Location: ({passenger_lat}, {passenger_lon})")
    
    # Bus heading North, passengers in different positions
    buses = [
        {
            'id': 1,
            'name': 'North Bus - Passenger East',
            'route': 'Test',
            'lat': 14.5450,
            'lon': 121.0300,
            'heading': 0  # North
        },
        {
            'id': 2,
            'name': 'East Bus - Passenger South',
            'route': 'Test',
            'lat': 14.5500,
            'lon': 121.0250,
            'heading': 90  # East
        },
        {
            'id': 3,
            'name': 'South Bus - Passenger West',
            'route': 'Test',
            'lat': 14.5550,
            'lon': 121.0300,
            'heading': 180  # South
        },
        {
            'id': 4,
            'name': 'West Bus - Passenger North',
            'route': 'Test',
            'lat': 14.5500,
            'lon': 121.0350,
            'heading': 270  # West
        }
    ]
    
    relevant, all_analyzed = detector.get_all_buses_analysis(buses, passenger_lat, passenger_lon)
    
    print_separator("Side Detection Results")
    for bus in all_analyzed:
        print(f"\n🚌 {bus['name']}")
        print(f"   Heading: {bus['heading']}°")
        print(f"   Passenger on: {bus['side']} side")
        print(f"   Approaching: {'Yes' if bus['approaching'] else 'No'}")


def test_distance_threshold():
    """Test distance threshold filtering"""
    print_separator("TEST 3: Distance Threshold")
    
    # Test with different thresholds
    thresholds = [0.5, 1.0, 2.0]
    
    passenger_lat = 14.5500
    passenger_lon = 121.0300
    
    buses = [
        {'id': 1, 'name': 'Bus A', 'route': 'R1', 'lat': 14.5450, 'lon': 121.0300, 'heading': 0},  # ~555m
        {'id': 2, 'name': 'Bus B', 'route': 'R2', 'lat': 14.5420, 'lon': 121.0300, 'heading': 0},  # ~888m
        {'id': 3, 'name': 'Bus C', 'route': 'R3', 'lat': 14.5350, 'lon': 121.0300, 'heading': 0},  # ~1.6km
    ]
    
    for threshold in thresholds:
        print(f"\n\n🎯 Testing with {threshold}km ({int(threshold * 1000)}m) threshold")
        print("-" * 70)
        
        detector = BusDetectionAlgorithm(max_distance_km=threshold)
        relevant = detector.find_relevant_buses(buses, passenger_lat, passenger_lon)
        
        print(f"Relevant buses found: {len(relevant)}")
        for bus in relevant:
            print(f"  ✓ {bus['name']}: {bus['distance_m']}m")


def test_your_data():
    """Template for testing with your own data"""
    print_separator("TEST 4: Your Custom Data")
    
    detector = BusDetectionAlgorithm(max_distance_km=0.5)
    
    # TODO: Replace with your actual data
    passenger_lat = 14.5500  # Your passenger latitude
    passenger_lon = 121.0300  # Your passenger longitude
    
    # TODO: Replace with your actual bus data
    buses = [
        {
            'id': 1,
            'name': 'Your Bus Name',
            'route': 'Your Route',
            'lat': 14.5450,  # Bus latitude
            'lon': 121.0300,  # Bus longitude
            'heading': 0  # Bus heading (0-360)
        }
    ]
    
    print(f"\n📍 Passenger: ({passenger_lat}, {passenger_lon})")
    print(f"🚌 Testing {len(buses)} bus(es)")
    
    relevant = detector.find_relevant_buses(buses, passenger_lat, passenger_lon)
    
    print_separator("Results")
    if relevant:
        print(f"\n✓ Found {len(relevant)} relevant bus(es):")
        for i, bus in enumerate(relevant, 1):
            print_bus_info(bus, i)
    else:
        print("\n❌ No relevant buses found")
        print("\nShowing all buses for debugging:")
        _, all_analyzed = detector.get_all_buses_analysis(buses, passenger_lat, passenger_lon)
        for bus in all_analyzed:
            print_bus_info(bus)


def main():
    """Run all tests"""
    print("\n")
    print("╔" + "=" * 68 + "╗")
    print("║" + " " * 15 + "BUS DETECTION ALGORITHM TEST SUITE" + " " * 19 + "║")
    print("╚" + "=" * 68 + "╝")
    
    # Run all test scenarios
    test_basic_scenario()
    test_side_detection()
    test_distance_threshold()
    test_your_data()
    
    print_separator("Tests Complete")
    print("\n✓ All tests finished!")
    print("\nTo use with your own data:")
    print("1. Edit the test_your_data() function")
    print("2. Replace passenger_lat, passenger_lon with your coordinates")
    print("3. Replace the buses array with your actual bus data")
    print("4. Run: python test_algorithm.py")
    print()


if __name__ == '__main__':
    main()