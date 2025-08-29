# YBS Bus Finder

A web application that helps users find the best Yangon Bus Service (YBS) routes to their destinations.

## Features

- 🌍 Automatic location detection with fallback support
- 🚌 Find nearest bus stops using GPS coordinates
- 🔍 Search destinations in English or Myanmar
- 📍 Calculate optimal bus routes with distances
- 📱 Responsive design for mobile and desktop
- 🎨 Modern, user-friendly interface

## Quick Start

1. **Start the application**:
   ```bash
   cd ybs_bus_finder
   source venv/bin/activate
   python src/main.py
   ```

2. **Open in browser**: http://localhost:5001

3. **Use the app**:
   - Allow location access (or use default location)
   - Enter your destination (e.g., "Sule Pagoda", "Dagon")
   - Click "Find Bus Routes"
   - View available routes with distances

## Data Coverage

- **2,093 bus stops** with GPS coordinates
- **89 bus routes** with complete stop sequences
- **Bilingual support** (English and Myanmar)
- **Real distance calculations** using Haversine formula

## Technical Stack

- **Frontend**: HTML, CSS, JavaScript (vanilla)
- **Backend**: Flask (Python)
- **Data**: TSV files and JSON route data
- **APIs**: RESTful endpoints with JSON responses

## API Endpoints

- `POST /api/nearest-stop` - Find nearest bus stop
- `POST /api/find-routes` - Find routes to destination
- `GET /api/stops` - List bus stops (debug)
- `GET /api/routes` - List routes (debug)

## Requirements

- Python 3.11+
- Flask and Flask-CORS
- Modern web browser with geolocation support

## Project Structure

```
ybs_bus_finder/
├── src/
│   ├── main.py              # Flask app
│   ├── routes/ybs.py        # API routes
│   └── static/index.html    # Frontend
├── routes/                  # Route data (JSON)
├── stops.tsv               # Bus stops data
└── requirements.txt        # Dependencies
```

## License

This project uses open YBS data from the Myanmar transportation community.

---

For detailed documentation, see `ybs_bus_finder_documentation.md`

