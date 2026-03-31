# API Documentation

## Base URL
```
http://localhost:8000/api/
http://localhost:8000/disaster/api/
http://localhost:8000/hospital/api/
```

## Authentication
Currently no authentication required. Add in production using DRF tokens or JWT.

---

## Endpoints

### 1. Make Disaster Prediction

**Endpoint**: `POST /disaster/api/predict/`

**Description**: Predict disaster type and magnitude for given coordinates

**Request**:
```json
{
    "latitude": 20.5937,
    "longitude": 78.9629
}
```

**Parameters**:
- `latitude` (float, required): -90 to 90
- `longitude` (float, required): -180 to 180

**Response** (Success):
```json
{
    "success": true,
    "disaster_type": "earthquake",
    "magnitude": 5.45,
    "risk_level": "Medium"
}
```

**Response** (Error):
```json
{
    "success": false,
    "error": "Invalid coordinates"
}
```

**Status Codes**:
- 200: Success
- 400: Bad request
- 500: Server error

---

### 2. Get Geographic Data

**Endpoint**: `GET /disaster/api/data/`

**Description**: Get GeoJSON data for earthquakes, floods, or cyclones

**Query Parameters**:
- `type` (string, optional): 'earthquakes', 'floods', 'cyclones'
  - Default: all types
  - Limit: 100 records

**Response**:
```json
{
    "type": "FeatureCollection",
    "features": [
        {
            "type": "Feature",
            "geometry": {
                "type": "Point",
                "coordinates": [78.9629, 20.5937]
            },
            "properties": {
                "magnitude": 5.2,
                "location": "Delhi",
                "disaster_type": "earthquake"
            }
        }
    ]
}
```

**Example Requests**:
```bash
# Get all disasters
GET /disaster/api/data/

# Get only earthquakes
GET /disaster/api/data/?type=earthquakes

# Get only floods
GET /disaster/api/data/?type=floods

# Get cyclones
GET /disaster/api/data/?type=cyclones
```

---

### 3. Find Nearby Hospitals

**Endpoint**: `GET /hospital/api/nearby/`

**Description**: Find hospitals near a given location

**Query Parameters**:
- `latitude` (float, required): -90 to 90
- `longitude` (float, required): -180 to 180
- `radius` (float, optional): Search radius in kilometers
  - Default: 50 km
  - Max: 500 km

**Response**:
```json
{
    "success": true,
    "hospitals": [
        {
            "id": 1,
            "name": "Central Hospital",
            "latitude": 20.5937,
            "longitude": 78.9629,
            "distance": 2.34,
            "address": "123 Main St",
            "phone": "0120-1234567",
            "beds": 200
        },
        {
            "id": 2,
            "name": "City Medical Center",
            "latitude": 20.6000,
            "longitude": 78.9700,
            "distance": 5.67,
            "address": "456 Secondary St",
            "phone": "0120-7654321",
            "beds": 150
        }
    ]
}
```

**Example Requests**:
```bash
# Find hospitals within 50 km (default)
GET /hospital/api/nearby/?latitude=20.5937&longitude=78.9629

# Find hospitals within 10 km
GET /hospital/api/nearby/?latitude=20.5937&longitude=78.9629&radius=10

# Find hospitals within 100 km
GET /hospital/api/nearby/?latitude=20.5937&longitude=78.9629&radius=100
```

**Status Codes**:
- 200: Success
- 400: Bad request
- 500: Server error

---

## Using with JavaScript/Frontend

### Fetch Example

```javascript
// Make prediction
async function predictDisaster(lat, lon) {
    const response = await fetch('/disaster/api/predict/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            latitude: lat,
            longitude: lon
        })
    });
    
    const data = await response.json();
    console.log(data);
    return data;
}

// Get nearby hospitals
async function getNearbyHospitals(lat, lon, radius = 50) {
    const url = `/hospital/api/nearby/?latitude=${lat}&longitude=${lon}&radius=${radius}`;
    const response = await fetch(url);
    const data = await response.json();
    return data.hospitals;
}

// Get disaster data
async function getDisasterData(type = null) {
    const url = type ? `/disaster/api/data/?type=${type}` : '/disaster/api/data/';
    const response = await fetch(url);
    const data = await response.json();
    return data.features;
}
```

### jQuery Example

```javascript
// Make prediction with jQuery
$.ajax({
    url: '/disaster/api/predict/',
    type: 'POST',
    contentType: 'application/json',
    data: JSON.stringify({
        latitude: 20.5937,
        longitude: 78.9629
    }),
    success: function(data) {
        console.log(data);
        if (data.success) {
            alert('Risk Level: ' + data.risk_level);
        }
    }
});
```

### Axios Example

```javascript
// Make prediction with axios
axios.post('/disaster/api/predict/', {
    latitude: 20.5937,
    longitude: 78.9629
})
.then(response => {
    console.log(response.data);
})
.catch(error => {
    console.error(error);
});
```

---

## Using with Python/Backend

### Python Requests Example

```python
import requests
import json

# Make prediction
response = requests.post(
    'http://localhost:8000/disaster/api/predict/',
    json={
        'latitude': 20.5937,
        'longitude': 78.9629
    }
)
data = response.json()
print(data)

# Get nearby hospitals
response = requests.get(
    'http://localhost:8000/hospital/api/nearby/',
    params={
        'latitude': 20.5937,
        'longitude': 78.9629,
        'radius': 50
    }
)
hospitals = response.json()['hospitals']
for hospital in hospitals:
    print(f"{hospital['name']}: {hospital['distance']} km away")
```

---

## Using with cURL

```bash
# Make prediction
curl -X POST http://localhost:8000/disaster/api/predict/ \
  -H "Content-Type: application/json" \
  -d '{"latitude": 20.5937, "longitude": 78.9629}'

# Get disaster data
curl http://localhost:8000/disaster/api/data/?type=earthquakes

# Find nearby hospitals
curl "http://localhost:8000/hospital/api/nearby/?latitude=20.5937&longitude=78.9629&radius=50"
```

---

## Response Format

All API responses follow this format:

### Success Response
```json
{
    "success": true,
    "data": {...}
}
```

### Error Response
```json
{
    "success": false,
    "error": "Error message here"
}
```

---

## Error Codes

| Code | Message | Solution |
|------|---------|----------|
| 400 | Invalid coordinates | Ensure latitude is -90 to 90 and longitude is -180 to 180 |
| 400 | Missing parameter | Check all required parameters are provided |
| 404 | Endpoint not found | Verify the URL is correct |
| 500 | Server error | Check server logs for details |

---

## Rate Limiting

Currently no rate limiting. Add in production using:
- django-ratelimit
- DRF throttling

---

## CORS

CORS is enabled for:
- http://localhost:3000
- http://127.0.0.1:3000

Update in settings.py for production.

---

## Pagination

Data endpoints support pagination:
```
GET /api/endpoint/?page=2&page_size=50
```

---

## Filtering

History endpoint supports filters:
```
GET /disaster/history/?disaster_type=earthquake&min_magnitude=5.0
```

---

## Versioning

Current API Version: 1.0
Future versions planned for 2.0

---

## Deprecation Policy

Endpoints marked as deprecated will be supported for 6 months before removal.

---

## Support

For API questions or issues:
- Check documentation
- Review example code
- Check server logs
- Create GitHub issue

---

Last Updated: March 30, 2024
API Version: 1.0
