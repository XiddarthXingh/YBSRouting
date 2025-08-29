import json
import csv
import math
import os
from flask import Blueprint, request, jsonify
from flask_cors import CORS

ybs_bp = Blueprint('ybs', __name__)
CORS(ybs_bp)

# Global variables to store data
bus_stops = []
bus_routes = {}

def load_bus_stops():
    """Load bus stops from TSV file"""
    global bus_stops
    stops_file = os.path.join(os.path.dirname(__file__), '..', '..', '..', 'stops.tsv')
    
    try:
        with open(stops_file, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file, delimiter='\t')
            bus_stops = []
            for row in reader:
                try:
                    stop = {
                        'id': int(row['id']),
                        'lat': float(row['lat']),
                        'lng': float(row['lng']),
                        'name_en': row['name_en'],
                        'name_mm': row['name_mm'],
                        'road_en': row['road_en'],
                        'road_mm': row['road_mm'],
                        'township_en': row['township_en'],
                        'township_mm': row['township_mm']
                    }
                    bus_stops.append(stop)
                except (ValueError, KeyError) as e:
                    print(f"Error parsing stop row: {row}, error: {e}")
                    continue
        print(f"Loaded {len(bus_stops)} bus stops")
    except FileNotFoundError:
        print(f"Bus stops file not found: {stops_file}")
    except Exception as e:
        print(f"Error loading bus stops: {e}")

def load_bus_routes():
    """Load bus routes from JSON files"""
    global bus_routes
    routes_dir = os.path.join(os.path.dirname(__file__), '..', '..', '..', 'routes')
    
    try:
        bus_routes = {}
        for filename in os.listdir(routes_dir):
            if filename.endswith('.json') and not filename.endswith('.json.1') and not filename.endswith('.json.2'):
                route_file = os.path.join(routes_dir, filename)
                try:
                    with open(route_file, 'r', encoding='utf-8') as file:
                        route_data = json.load(file)
                        route_id = route_data.get('route_id', filename.replace('.json', ''))
                        bus_routes[route_id] = route_data
                except Exception as e:
                    print(f"Error loading route {filename}: {e}")
                    continue
        print(f"Loaded {len(bus_routes)} bus routes")
    except FileNotFoundError:
        print(f"Routes directory not found: {routes_dir}")
    except Exception as e:
        print(f"Error loading bus routes: {e}")

def calculate_distance(lat1, lng1, lat2, lng2):
    """Calculate distance between two points using Haversine formula"""
    R = 6371000  # Earth's radius in meters
    
    lat1_rad = math.radians(lat1)
    lat2_rad = math.radians(lat2)
    delta_lat = math.radians(lat2 - lat1)
    delta_lng = math.radians(lng2 - lng1)
    
    a = (math.sin(delta_lat / 2) * math.sin(delta_lat / 2) +
         math.cos(lat1_rad) * math.cos(lat2_rad) *
         math.sin(delta_lng / 2) * math.sin(delta_lng / 2))
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    
    return R * c

def find_nearest_stop(lat, lng):
    """Find the nearest bus stop to given coordinates"""
    if not bus_stops:
        return None, float('inf')
    
    nearest_stop = None
    min_distance = float('inf')
    
    for stop in bus_stops:
        distance = calculate_distance(lat, lng, stop['lat'], stop['lng'])
        if distance < min_distance:
            min_distance = distance
            nearest_stop = stop
    
    return nearest_stop, min_distance

def find_stops_by_name(destination):
    """Find bus stops that match the destination name"""
    matching_stops = []
    destination_lower = destination.lower()
    
    for stop in bus_stops:
        # Check both English and Myanmar names
        if (destination_lower in stop['name_en'].lower() or 
            destination_lower in stop['name_mm'].lower() or
            destination_lower in stop['road_en'].lower() or
            destination_lower in stop['road_mm'].lower() or
            destination_lower in stop['township_en'].lower() or
            destination_lower in stop['township_mm'].lower()):
            matching_stops.append(stop)
    
    return matching_stops

def find_routes_between_stops(origin_stop_id, destination_stops):
    """Find bus routes that connect origin stop to any of the destination stops"""
    routes_found = []
    
    for route_id, route_data in bus_routes.items():
        try:
            # Get the stops sequence for this route
            stops_sequence = route_data.get('stops', [])
            if not stops_sequence:
                continue
            
            # Check if origin stop is in this route
            origin_index = None
            for i, stop_id in enumerate(stops_sequence):
                if stop_id == origin_stop_id:
                    origin_index = i
                    break
            
            if origin_index is None:
                continue
            
            # Check if any destination stop is in this route after origin
            for dest_stop in destination_stops:
                dest_index = None
                for i, stop_id in enumerate(stops_sequence):
                    if stop_id == dest_stop['id'] and i > origin_index:
                        dest_index = i
                        break
                
                if dest_index is not None:
                    # Found a route that connects origin to this destination
                    # Get origin stop coordinates for distance calculation
                    origin_stop_data = next((stop for stop in bus_stops if stop['id'] == origin_stop_id), None)
                    if origin_stop_data:
                        distance_to_dest = calculate_distance(
                            origin_stop_data['lat'], origin_stop_data['lng'],
                            dest_stop['lat'], dest_stop['lng']
                        )
                    else:
                        distance_to_dest = 0
                    
                    route_info = {
                        'route_number': route_data.get('route_id', route_id),
                        'route_name': route_data.get('name', 'Unknown Route'),
                        'origin_stop': origin_stop_data['name_en'] if origin_stop_data else 'Unknown',
                        'destination_stop': dest_stop['name_en'],
                        'distance_to_destination': distance_to_dest
                    }
                    
                    routes_found.append(route_info)
                    break  # Only add this route once, even if it connects to multiple destination stops
        
        except Exception as e:
            print(f"Error processing route {route_id}: {e}")
            continue
    
    # Sort routes by distance to destination
    routes_found.sort(key=lambda x: x['distance_to_destination'])
    
    return routes_found

# Initialize data when module is loaded
load_bus_stops()
load_bus_routes()

@ybs_bp.route('/nearest-stop', methods=['POST'])
def get_nearest_stop():
    """Find the nearest bus stop to user's location"""
    try:
        data = request.get_json()
        if not data or 'lat' not in data or 'lng' not in data:
            return jsonify({'success': False, 'message': 'Latitude and longitude are required'}), 400
        
        lat = float(data['lat'])
        lng = float(data['lng'])
        
        nearest_stop, distance = find_nearest_stop(lat, lng)
        
        if nearest_stop is None:
            return jsonify({'success': False, 'message': 'No bus stops found'}), 404
        
        return jsonify({
            'success': True,
            'stop': nearest_stop,
            'distance': distance
        })
    
    except Exception as e:
        print(f"Error in get_nearest_stop: {e}")
        return jsonify({'success': False, 'message': 'Internal server error'}), 500

@ybs_bp.route('/find-routes', methods=['POST'])
def find_bus_routes():
    """Find bus routes from origin stop to destination"""
    try:
        data = request.get_json()
        if not data or 'origin_stop' not in data or 'destination' not in data:
            return jsonify({'success': False, 'message': 'Origin stop and destination are required'}), 400
        
        origin_stop = data['origin_stop']
        destination = data['destination']
        
        # Find destination stops that match the destination name
        destination_stops = find_stops_by_name(destination)
        
        if not destination_stops:
            return jsonify({
                'success': False, 
                'message': f'No bus stops found matching "{destination}"'
            }), 404
        
        # Find routes between origin and destination stops
        routes = find_routes_between_stops(origin_stop['id'], destination_stops)
        
        return jsonify({
            'success': True,
            'routes': routes,
            'destination_stops_found': len(destination_stops)
        })
    
    except Exception as e:
        print(f"Error in find_bus_routes: {e}")
        return jsonify({'success': False, 'message': 'Internal server error'}), 500

@ybs_bp.route('/stops', methods=['GET'])
def get_all_stops():
    """Get all bus stops (for debugging)"""
    return jsonify({
        'success': True,
        'stops': bus_stops[:10],  # Return first 10 stops for testing
        'total_stops': len(bus_stops)
    })

@ybs_bp.route('/routes', methods=['GET'])
def get_all_routes():
    """Get all bus routes (for debugging)"""
    route_summary = []
    for route_id, route_data in list(bus_routes.items())[:10]:  # First 10 routes
        route_summary.append({
            'route_id': route_id,
            'name': route_data.get('name', 'Unknown'),
            'stops_count': len(route_data.get('stops', []))
        })
    
    return jsonify({
        'success': True,
        'routes': route_summary,
        'total_routes': len(bus_routes)
    })

