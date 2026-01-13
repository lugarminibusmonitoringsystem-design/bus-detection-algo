"""
Bus Side Detection Algorithm
Determines if a bus is relevant to show to a passenger based on:
1. Distance (proximity)
2. Side (left or right relative to bus direction)
3. Approaching (moving toward or away from passenger)
"""

import math
from typing import List, Dict, Tuple


class BusDetectionAlgorithm:
    """Main class for bus detection and side analysis"""
    
    def __init__(self, max_distance_km: float = 0.5):
        """
        Initialize the algorithm.
        
        Args:
            max_distance_km: Maximum distance to consider a bus relevant (default 500m)
        """
        self.max_distance_km = max_distance_km
        self.earth_radius_km = 6371
    
    def calculate_bearing(self, lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """
        Calculate bearing from point 1 to point 2 in degrees (0-360).
        
        Args:
            lat1, lon1: Starting point coordinates
            lat2, lon2: Ending point coordinates
            
        Returns:
            Bearing in degrees (0=North, 90=East, 180=South, 270=West)
        """
        phi1 = math.radians(lat1)
        phi2 = math.radians(lat2)
        delta_lambda = math.radians(lon2 - lon1)
        
        y = math.sin(delta_lambda) * math.cos(phi2)
        x = math.cos(phi1) * math.sin(phi2) - math.sin(phi1) * math.cos(phi2) * math.cos(delta_lambda)
        
        bearing = math.atan2(y, x)
        bearing_degrees = math.degrees(bearing)
        
        return (bearing_degrees + 360) % 360
    
    def calculate_distance(self, lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """
        Calculate distance between two points using Haversine formula.
        
        Args:
            lat1, lon1: First point coordinates
            lat2, lon2: Second point coordinates
            
        Returns:
            Distance in kilometers
        """
        phi1 = math.radians(lat1)
        phi2 = math.radians(lat2)
        delta_phi = math.radians(lat2 - lat1)
        delta_lambda = math.radians(lon2 - lon1)
        
        a = math.sin(delta_phi / 2) ** 2 + \
            math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda / 2) ** 2
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
        
        return self.earth_radius_km * c
    
    def get_side(self, bus_lat: float, bus_lon: float, bus_heading: float, 
                 passenger_lat: float, passenger_lon: float) -> str:
        """
        Determine if passenger is on LEFT or RIGHT side of bus.
        
        Args:
            bus_lat, bus_lon: Bus coordinates
            bus_heading: Direction bus is traveling (0-360 degrees)
            passenger_lat, passenger_lon: Passenger coordinates
            
        Returns:
            "LEFT" or "RIGHT"
        """
        bearing_to_passenger = self.calculate_bearing(bus_lat, bus_lon, passenger_lat, passenger_lon)
        relative_bearing = bearing_to_passenger - bus_heading
        
        # Normalize to -180 to 180
        if relative_bearing > 180:
            relative_bearing -= 360
        if relative_bearing < -180:
            relative_bearing += 360
        
        return "RIGHT" if relative_bearing > 0 else "LEFT"
    
    def is_approaching(self, bus_lat: float, bus_lon: float, bus_heading: float,
                      passenger_lat: float, passenger_lon: float) -> bool:
        """
        Check if bus is moving toward passenger using dot product.
        
        Args:
            bus_lat, bus_lon: Bus coordinates
            bus_heading: Direction bus is traveling (0-360 degrees)
            passenger_lat, passenger_lon: Passenger coordinates
            
        Returns:
            True if approaching, False if moving away
        """
        to_passenger_lat = passenger_lat - bus_lat
        to_passenger_lon = passenger_lon - bus_lon
        
        bus_heading_rad = math.radians(bus_heading)
        bus_dir_lat = math.cos(bus_heading_rad)
        bus_dir_lon = math.sin(bus_heading_rad)
        
        dot_product = to_passenger_lat * bus_dir_lat + to_passenger_lon * bus_dir_lon
        
        return dot_product > 0
    
    def analyze_bus(self, bus: Dict, passenger_lat: float, passenger_lon: float) -> Dict:
        """
        Analyze a single bus relative to passenger.
        
        Args:
            bus: Dictionary with 'id', 'lat', 'lon', 'heading', and optional 'name', 'route'
            passenger_lat, passenger_lon: Passenger coordinates
        
        Returns:
            Dictionary with complete analysis results
        """
        distance = self.calculate_distance(bus['lat'], bus['lon'], passenger_lat, passenger_lon)
        side = self.get_side(bus['lat'], bus['lon'], bus['heading'], passenger_lat, passenger_lon)
        approaching = self.is_approaching(bus['lat'], bus['lon'], bus['heading'], 
                                        passenger_lat, passenger_lon)
        
        return {
            'id': bus['id'],
            'name': bus.get('name', f"Bus {bus['id']}"),
            'route': bus.get('route', 'Unknown'),
            'lat': bus['lat'],
            'lon': bus['lon'],
            'heading': bus['heading'],
            'distance_km': round(distance, 3),
            'distance_m': round(distance * 1000, 1),
            'side': side,
            'approaching': approaching,
            'relevant': distance <= self.max_distance_km and approaching
        }
    
    def find_relevant_buses(self, buses: List[Dict], passenger_lat: float, 
                           passenger_lon: float) -> List[Dict]:
        """
        Find all relevant buses (close and approaching), sorted by distance.
        
        Args:
            buses: List of bus dictionaries
            passenger_lat, passenger_lon: Passenger coordinates
        
        Returns:
            List of relevant buses sorted by distance
        """
        analyzed = [self.analyze_bus(bus, passenger_lat, passenger_lon) for bus in buses]
        relevant = [b for b in analyzed if b['relevant']]
        relevant.sort(key=lambda x: x['distance_km'])
        
        return relevant
    
    def get_all_buses_analysis(self, buses: List[Dict], passenger_lat: float,
                               passenger_lon: float) -> Tuple[List[Dict], List[Dict]]:
        """
        Get complete analysis of all buses.
        
        Args:
            buses: List of bus dictionaries
            passenger_lat, passenger_lon: Passenger coordinates
        
        Returns:
            Tuple of (relevant_buses, all_buses_analyzed)
        """
        all_analyzed = [self.analyze_bus(bus, passenger_lat, passenger_lon) for bus in buses]
        relevant = [b for b in all_analyzed if b['relevant']]
        relevant.sort(key=lambda x: x['distance_km'])
        
        return relevant, all_analyzed