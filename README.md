# Bus Detection Algorithm - Test Suite

A simple Python algorithm to detect which buses are relevant to show to a passenger based on proximity, direction, and whether the bus is approaching.

## 🎯 What This Does

This algorithm solves the problem of showing passengers only **relevant** buses:
- ✅ Buses that are **close enough** (within 500m by default)
- ✅ Buses that are **approaching** the passenger
- ✅ Correctly identifies if bus is on **LEFT or RIGHT** side

This prevents showing buses that:
- ❌ Already passed the passenger
- ❌ Are too far away
- ❌ Are on the wrong side of a divided highway

## 📁 Files
```
bus-detection-test/
├── setup.sh              # Setup script
├── bus_detection.py      # Core algorithm
├── test_algorithm.py     # Comprehensive test suite
├── simple_test.py        # Quick simple test
├── run_tests.sh          # Test runner script
├── README.md            # This file
└── .gitignore           # Git ignore rules
```

## 🚀 Quick Start

### Step 1: Setup
```bash
# Make setup script executable
chmod +x setup.sh

# Run setup
./setup.sh
```

### Step 2: Run Tests
```bash
# Option A: Run comprehensive tests
python test_algorithm.py

# Option B: Run simple test
python simple_test.py

# Option C: Use the test runner
chmod +x run_tests.sh
./run_tests.sh
```

## 📝 Usage in Your Code

### Basic Usage
```python
from bus_detection import BusDetectionAlgorithm

# Initialize with 500m radius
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
    }
]

# Get relevant buses
relevant = detector.find_relevant_buses(buses, passenger_lat, passenger_lon)

# Use results
for bus in relevant:
    print(f"Show: {bus['name']} - {bus['distance_m']}m away on {bus['side']} side")
```

### Advanced Usage
```python
# Get both relevant and all analyzed buses
relevant, all_analyzed = detector.get_all_buses_analysis(
    buses, 
    passenger_lat, 
    passenger_lon
)

# Check individual bus
bus_analysis = detector.analyze_bus(bus, passenger_lat, passenger_lon)
print(f"Distance: {bus_analysis['distance_m']}m")
print(f"Side: {bus_analysis['side']}")
print(f"Approaching: {bus_analysis['approaching']}")
print(f"Relevant: {bus_analysis['relevant']}")
```

## 🔧 Customizing

### Change Detection Radius
```python
# 1km radius
detector = BusDetectionAlgorithm(max_distance_km=1.0)

# 200m radius
detector = BusDetectionAlgorithm(max_distance_km=0.2)
```

### Bus Data Format

Each bus requires:
```python
{
    'id': 1,                    # Required: Unique identifier
    'lat': 14.5450,            # Required: Latitude
    'lon': 121.0300,           # Required: Longitude
    'heading': 0,              # Required: Direction (0-360°)
    'name': 'Bus 101',         # Optional: Display name
    'route': 'EDSA-Cubao'      # Optional: Route name
}
```

### Heading Reference

- **0°** = North (↑)
- **90°** = East (→)
- **180°** = South (↓)
- **270°** = West (←)

## 🧪 Test Scenarios

### Test 1: Basic Scenarios
Tests buses in different positions relative to passenger.

### Test 2: Side Detection
Verifies LEFT/RIGHT detection for all directions.

### Test 3: Distance Threshold
Tests filtering with different distance thresholds.

### Test 4: Your Custom Data
Template for testing with your actual bus data.

## 📊 Example Output
```
📍 Passenger at: (14.5500, 121.0300)
🚌 Total buses: 3
✓ Relevant buses: 2

==============================================================
BUSES TO SHOW TO USER:
==============================================================

1. Bus 101 (EDSA-Cubao)
   Distance: 555.0m
   Side: LEFT
   Approaching: Yes

2. Bus 303 (Ortigas-BGC)
   Distance: 350.0m
   Side: RIGHT
   Approaching: Yes
```

## 🔍 How It Works

The algorithm uses three key checks:

### 1. Distance Calculation
Uses the **Haversine formula** for accurate GPS distance calculation on Earth's curved surface.
```python
distance = detector.calculate_distance(bus_lat, bus_lon, passenger_lat, passenger_lon)
```

### 2. Side Detection (LEFT/RIGHT)
Calculates the **relative bearing** between bus heading and passenger position.
```python
side = detector.get_side(bus_lat, bus_lon, bus_heading, passenger_lat, passenger_lon)
# Returns: "LEFT" or "RIGHT"
```

### 3. Approach Detection
Uses **dot product** to determine if bus is moving toward or away from passenger.
```python
approaching = detector.is_approaching(bus_lat, bus_lon, bus_heading, passenger_lat, passenger_lon)
# Returns: True or False
```

### 4. Filtering
Only buses that pass ALL checks are marked as relevant:
- ✅ Distance ≤ max_distance_km
- ✅ Approaching = True

## 🐛 Troubleshooting

### No relevant buses found

Check if:
1. Bus heading is correct (0-360°)
2. Distance is within threshold
3. Bus is actually approaching (not moving away)

### Wrong side detection

Verify:
1. Bus heading matches actual direction
2. Coordinates are in correct order (lat, lon)

### Distance seems wrong

Ensure:
1. Coordinates are in decimal degrees
2. Latitude/longitude are not swapped

## 💡 Tips

1. **Start with simple_test.py** to verify basic functionality
2. **Use test_algorithm.py** for comprehensive testing
3. **Modify test_your_data()** function to test with real data
4. **Adjust max_distance_km** based on your needs

## 📚 Integration Examples

### With Flask API
```python
from flask import Flask, request, jsonify
from bus_detection import BusDetectionAlgorithm

app = Flask(__name__)
detector = BusDetectionAlgorithm(max_distance_km=0.5)

@app.route('/api/relevant-buses', methods=['POST'])
def get_relevant_buses():
    data = request.json
    relevant = detector.find_relevant_buses(
        data['buses'],
        data['passenger']['lat'],
        data['passenger']['lon']
    )
    return jsonify({'relevant': relevant})
```

### With Mobile App
```python
# In your backend service
def get_buses_for_user(user_lat, user_lon, all_buses):
    detector = BusDetectionAlgorithm(max_distance_km=0.5)
    return detector.find_relevant_buses(all_buses, user_lat, user_lon)
```

## 🤝 Contributing

Feel free to modify and extend the algorithm for your needs!

## 📄 License

MIT License - Free to use and modify

## ❓ Questions?

1. Run the test suite: `python test_algorithm.py`
2. Check