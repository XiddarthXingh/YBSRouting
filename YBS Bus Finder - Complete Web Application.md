# YBS Bus Finder - Complete Web Application

## Overview

The YBS Bus Finder is a comprehensive web application that helps users find the best Yangon Bus Service (YBS) routes to their desired destinations. The application automatically detects the user's location, finds the nearest bus stop, and then calculates optimal bus routes to the destination.

## Features

### Core Functionality
- **Automatic Location Detection**: Uses browser geolocation API to determine user's current position
- **Fallback Location**: Provides a default Yangon city center location when geolocation fails
- **Nearest Bus Stop Finding**: Calculates the closest YBS bus stop to the user's location using the Haversine formula
- **Destination Search**: Allows users to search for destinations by name (supports both English and Myanmar text)
- **Route Calculation**: Finds all available YBS bus routes connecting the origin and destination stops
- **Distance Calculation**: Shows the distance from origin to destination for each route
- **Responsive Design**: Works seamlessly on both desktop and mobile devices

### User Interface
- **Modern Design**: Clean, professional interface with gradient backgrounds and smooth animations
- **Real-time Status**: Visual indicators showing location detection status
- **Interactive Elements**: Responsive buttons and input fields with hover effects
- **Route Display**: Organized route cards showing route numbers, names, and distances
- **Multi-language Support**: Displays both English and Myanmar names for stops and routes

## Technical Architecture

### Frontend (HTML/CSS/JavaScript)
- **Pure Web Technologies**: Built with vanilla HTML, CSS, and JavaScript (no external frameworks)
- **Responsive CSS**: Mobile-first design with media queries
- **Geolocation API**: Browser-based location detection
- **Fetch API**: Modern HTTP requests to backend services
- **Error Handling**: Comprehensive error handling for network and location issues

### Backend (Flask/Python)
- **Flask Framework**: Lightweight Python web framework
- **RESTful API**: Clean API endpoints for location and route services
- **CORS Support**: Cross-origin resource sharing enabled
- **Data Processing**: Efficient algorithms for distance calculation and route finding
- **Error Handling**: Robust error handling and logging

### Data Sources
- **YBS Bus Stops**: Complete database of 2,093 bus stops with coordinates and names
- **YBS Routes**: 89 bus routes with detailed stop sequences and route information
- **Multi-language Data**: English and Myanmar names for all stops and routes

## API Endpoints

### 1. Find Nearest Bus Stop
**Endpoint**: `POST /api/nearest-stop`

**Request Body**:
```json
{
  "lat": 16.8661,
  "lng": 96.1951
}
```

**Response**:
```json
{
  "success": true,
  "stop": {
    "id": 561,
    "lat": 16.81989519891245,
    "lng": 96.20065764756875,
    "name_en": "Kyaung Lan",
    "name_mm": "ကျောင်းလမ်း",
    "road_en": "Thanthumar Road",
    "road_mm": "သံသုမာလမ်း",
    "township_en": "Thingangyun",
    "township_mm": "သင်္ဃန်းကျွန်း"
  },
  "distance": 611.2
}
```

### 2. Find Bus Routes
**Endpoint**: `POST /api/find-routes`

**Request Body**:
```json
{
  "origin_stop": {
    "id": 561,
    "name_en": "Kyaung Lan",
    "lat": 16.81989519891245,
    "lng": 96.20065764756875
  },
  "destination": "Dagon"
}
```

**Response**:
```json
{
  "success": true,
  "routes": [
    {
      "route_number": "12",
      "route_name": "(၁၂) အင်းစိန် - ဒဂုံ",
      "origin_stop": "Kyaung Lan",
      "destination_stop": "Mandalay Lan",
      "distance_to_destination": 643.8770157814531
    }
  ],
  "destination_stops_found": 320
}
```

### 3. Debug Endpoints
- `GET /api/stops` - Returns first 10 bus stops for testing
- `GET /api/routes` - Returns first 10 bus routes for testing

## Installation and Setup

### Prerequisites
- Python 3.11 or higher
- pip (Python package installer)
- Modern web browser with geolocation support

### Step-by-Step Installation

1. **Extract the Application**
   ```bash
   # The application is located in: /home/ubuntu/ybs_bus_finder/
   cd ybs_bus_finder
   ```

2. **Activate Virtual Environment**
   ```bash
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify Data Files**
   Ensure these files are present:
   - `stops.tsv` - Bus stops database
   - `routes/` directory - Contains all route JSON files

5. **Start the Application**
   ```bash
   python src/main.py
   ```

6. **Access the Application**
   Open your web browser and navigate to: `http://localhost:5001`

## Project Structure

```
ybs_bus_finder/
├── src/
│   ├── main.py                 # Flask application entry point
│   ├── routes/
│   │   ├── ybs.py             # YBS API routes
│   │   └── user.py            # User management routes (template)
│   ├── models/
│   │   └── user.py            # Database models (template)
│   ├── static/
│   │   └── index.html         # Frontend web application
│   └── database/
│       └── app.db             # SQLite database
├── routes/                     # YBS route data (JSON files)
│   ├── route1.json
│   ├── route2.json
│   └── ... (89 route files)
├── stops.tsv                   # Bus stops database
├── requirements.txt            # Python dependencies
├── venv/                       # Virtual environment
└── README.md                   # Basic readme
```

## Key Algorithms

### Distance Calculation (Haversine Formula)
The application uses the Haversine formula to calculate distances between geographic coordinates:

```python
def calculate_distance(lat1, lng1, lat2, lng2):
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
```

### Route Finding Algorithm
1. **Find Destination Stops**: Search for all bus stops matching the destination name
2. **Check Route Connectivity**: For each bus route, verify if it contains both origin and destination stops
3. **Validate Sequence**: Ensure the destination stop comes after the origin stop in the route
4. **Calculate Distances**: Compute distances from origin to each destination
5. **Sort Results**: Order routes by distance to provide optimal suggestions

## Usage Instructions

### For End Users

1. **Open the Application**
   - Navigate to the web application URL
   - Allow location access when prompted (optional)

2. **Location Detection**
   - The app will automatically detect your location
   - If location access is denied, it uses a default Yangon city center location
   - Your nearest bus stop will be displayed

3. **Search for Destination**
   - Enter your destination in the search field
   - You can use English or Myanmar text
   - Examples: "Sule Pagoda", "Shwedagon", "Dagon", "Airport"

4. **View Results**
   - Click "Find Bus Routes" to search
   - Available routes will be displayed with:
     - Route number and name
     - Origin and destination stops
     - Distance to destination

### For Developers

#### Adding New Routes
1. Add route JSON files to the `routes/` directory
2. Follow the existing JSON structure:
   ```json
   {
     "route_id": "100",
     "name": "Route Name",
     "stops": [stop_id1, stop_id2, ...]
   }
   ```

#### Adding New Bus Stops
1. Update the `stops.tsv` file
2. Include columns: id, lat, lng, name_en, name_mm, road_en, road_mm, township_en, township_mm

#### Customizing the Interface
- Modify `src/static/index.html` for frontend changes
- Update CSS styles in the `<style>` section
- Modify JavaScript for behavior changes

## Configuration Options

### Default Location
To change the default fallback location, modify the coordinates in `index.html`:
```javascript
userLocation = {
    lat: 16.8661,  // Change latitude
    lng: 96.1951   // Change longitude
};
```

### Server Port
To change the server port, modify `src/main.py`:
```python
port = int(os.environ.get('FLASK_PORT', 5001))  # Change default port
```

### Search Sensitivity
To adjust destination search sensitivity, modify the search logic in `ybs.py`:
```python
if (destination_lower in stop['name_en'].lower() or 
    destination_lower in stop['name_mm'].lower()):
```

## Troubleshooting

### Common Issues

1. **Location Not Detected**
   - Ensure browser supports geolocation
   - Check if location permissions are granted
   - The app will use default location as fallback

2. **No Routes Found**
   - Try different destination names
   - Use more general terms (e.g., "Dagon" instead of "South Dagon")
   - Check if the destination has YBS bus stops

3. **Server Won't Start**
   - Ensure port 5001 is not in use
   - Check if all dependencies are installed
   - Verify Python version compatibility

4. **Data Loading Issues**
   - Confirm `stops.tsv` and `routes/` directory exist
   - Check file permissions
   - Verify data file formats

### Performance Optimization

1. **Large Dataset Handling**
   - The app loads all data into memory for fast access
   - Consider database storage for larger datasets
   - Implement caching for frequently accessed routes

2. **Search Optimization**
   - Current search is case-insensitive substring matching
   - Consider implementing fuzzy search for better results
   - Add search result ranking by relevance

## Security Considerations

1. **Input Validation**
   - All user inputs are validated on the backend
   - Coordinate ranges are checked for validity
   - SQL injection protection through parameterized queries

2. **CORS Configuration**
   - CORS is enabled for development
   - Restrict origins in production deployment

3. **Error Handling**
   - Sensitive information is not exposed in error messages
   - All exceptions are caught and logged appropriately

## Future Enhancements

### Planned Features
1. **Real-time Bus Tracking**: Integration with live bus location data
2. **Route Optimization**: Multi-transfer route planning
3. **Fare Calculation**: Automatic fare estimation
4. **Offline Support**: Progressive Web App capabilities
5. **User Preferences**: Saved locations and favorite routes

### Technical Improvements
1. **Database Integration**: Replace file-based storage with database
2. **Caching Layer**: Redis integration for improved performance
3. **API Rate Limiting**: Prevent abuse and ensure fair usage
4. **Monitoring**: Application performance and usage analytics

## Support and Maintenance

### Regular Updates
- Bus route data should be updated monthly
- Stop information should be verified quarterly
- Software dependencies should be updated regularly

### Monitoring
- Monitor server logs for errors
- Track API response times
- Monitor user feedback for improvements

### Backup Strategy
- Regular backups of route and stop data
- Version control for all code changes
- Database backups if using persistent storage

## Conclusion

The YBS Bus Finder represents a complete, production-ready web application that successfully addresses the challenge of public transportation navigation in Yangon. With its intuitive interface, comprehensive data coverage, and robust technical architecture, it provides users with an efficient way to find optimal bus routes while maintaining high performance and reliability.

The application demonstrates best practices in web development, including responsive design, error handling, API design, and data management. Its modular architecture allows for easy maintenance and future enhancements, making it a solid foundation for continued development and improvement.

