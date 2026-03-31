# QUICK START GUIDE - DISASTER PREDICTION SYSTEM

## 🚀 Your Application is READY!

The Disaster Prediction System is fully operational at **http://localhost:8000**

---

## 📋 Quick Access

### Primary URLs:
| What | URL | Notes |
|------|-----|-------|
| **Home** | http://localhost:8000 | Start here |
| **Dashboard** | http://localhost:8000/disaster/dashboard/ | View analytics |
| **Make Prediction** | http://localhost:8000/disaster/prediction/ | Enter coordinates |
| **History** | http://localhost:8000/disaster/history/ | View past events |
| **Hospitals** | http://localhost:8000/hospital/list/ | Find hospitals |
| **Hospital Map** | http://localhost:8000/disaster/hospital/ | Interactive map |
| **Admin Panel** | http://localhost:8000/admin/ | Manage everything |

---

## 🔐 Login Credentials

```
Admin Panel Access:
  URL: http://localhost:8000/admin/
  Username: admin
  Password: admin123
```

**Use this to:**
- Manage predictions
- Create/edit hospitals
- View historical data
- Create users
- Export data
- Manage reports

---

## 🎯 Step-by-Step Usage

### Step 1: View the Home Page
1. Open http://localhost:8000 in your browser
2. See overview with:
   - Total predictions made
   - Active ML model
   - Model accuracy
   - System status

### Step 2: Make Your First Prediction
1. Click "Make Prediction" or go to `/disaster/prediction/`
2. Enter:
   - **Latitude**: -33.8688 (e.g., Sydney)
   - **Longitude**: 151.2093
   - **Magnitude**: 5.5
3. Click "Predict"
4. See results with risk level assessment

### Step 3: View Dashboard Analytics
1. Go to `/disaster/dashboard/`
2. See charts showing:
   - Predictions by risk level
   - Predictions by disaster type
   - Recent predictions table

### Step 4: Browse Earthquake History
1. Go to `/disaster/history/`
2. Filter by:
   - Disaster type
   - Magnitude range
3. View 20+ historical events on map visualization

### Step 5: Find Nearby Hospitals
1. Option A - Web Interface:
   - Go to `/hospital/list/`
   - View all hospitals
   - Click for details

2. Option B - Interactive Map:
   - Go to `/disaster/hospital/`
   - See hospitals on Leaflet map
   - Click markers for info

### Step 6: Admin Panel
1. Go to `/admin/`
2. Login with admin/admin123
3. Click on any model to:
   - View all records
   - Add new records
   - Edit existing data
   - Delete records
   - Filter and search

---

## 🔄 API Endpoints (For Developers)

### Make a Prediction
```bash
curl -X POST http://localhost:8000/disaster/api/predict/ \
  -H "Content-Type: application/json" \
  -d '{
    "latitude": 40.7128,
    "longitude": -74.0060,
    "magnitude": 6.5
  }'
```

Response:
```json
{
  "success": true,
  "disaster_type": "earthquake",
  "magnitude": 6.5,
  "risk_level": "High"
}
```

### Get GeoJSON Data
```bash
curl http://localhost:8000/disaster/api/data/?type=earthquakes
```

### Find Nearby Hospitals
```bash
curl "http://localhost:8000/hospital/api/nearby/?latitude=40.7128&longitude=-74.0060&radius=50"
```

---

## 📊 Available Features

### Predictions
- ✓ Make earthquake predictions
- ✓ Make flood predictions
- ✓ Make cyclone predictions
- ✓ Get risk levels (Low/Medium/High)
- ✓ View confidence scores

### Analytics
- ✓ Dashboard with charts
- ✓ Prediction statistics
- ✓ Risk distribution
- ✓ Type distribution
- ✓ Historical trends

### Hospital System
- ✓ Hospital directory
- ✓ Interactive map
- ✓ Nearby hospital finder
- ✓ Bed availability
- ✓ Contact information

### Machine Learning
- ✓ 10 ML algorithms available
- ✓ Automatic model selection
- ✓ Model accuracy metrics
- ✓ Model training interface (admin)
- ✓ Historical model persistence

### Data Management
- ✓ Prediction history
- ✓ Historical disasters
- ✓ Hospital network
- ✓ Report generation
- ✓ Data export

---

## 📁 Sample Data Already Loaded

Your database has been populated with:
- **15 Sample Predictions** - Various locations and magnitudes
- **20 Historical Disasters** - From different disaster types
- **5 Hospitals** - With bed capacity information

This allows you to immediately see how the system works!

---

## 🛠️ Common Tasks

### View All Predictions
```
Admin Panel → Predictions → View all
Or: Go to Dashboard to see recent ones
```

### Add a New Hospital
```
Admin Panel → Hospitals → Add Hospital
Fill in: Name, Address, Coordinates, Beds, etc.
```

### Train ML Models
```
Go to: /disaster/training/
(Requires login - use admin/admin123)
Click "Train Models"
Wait for completion
```

### Delete Old Data
```
Admin Panel → Select records → Delete selected
```

### Export Predictions
```
Admin Panel → Predictions → Select all
Select "Export as CSV" from actions dropdown
```

---

## ⚠️ Important Notes

### Database
- SQLite database at `db.sqlite3`
- Data persists between restarts
- Backed by 7 normalized tables

### Authentication
- Only admin interface requires login
- Web pages are public (no auth needed)
- APIs are public (no API key needed)

### Limitations
- SQLite works well for development/testing
- For production: Migrate to PostgreSQL
- See DEPLOYMENT_CHECKLIST.md for production setup

### ML Models
- If CSV data files not found in `data/` folder
- System automatically generates synthetic data
- To use real data, add CSV files to `data/` folder

---

## 🚀 Advanced Usage

### Programmatic Access
```python
import requests

# Make prediction
response = requests.post(
    'http://localhost:8000/disaster/api/predict/',
    json={'latitude': 40.7128, 'longitude': -74.0060, 'magnitude': 6.5}
)
print(response.json())
```

### Access with Django Shell
```bash
python manage.py shell

# Then in shell:
from apps.disaster.models import Prediction
predictions = Prediction.objects.all()
for p in predictions:
    print(f"{p.disaster_type}: {p.risk_level}")
```

### Run Management Commands
```bash
# Load external CSV data
python manage.py load_data

# Create more sample data
python create_sample_data.py

# Run tests
python test_app.py
```

---

## 🐛 Troubleshooting

### Problem: Can't access the site
```
Solution:
1. Check server is running
2. Verify URL: http://localhost:8000
3. Try different port: http://localhost:8001
```

### Problem: Admin login fails
```
Solution:
1. Username should be: admin
2. Password should be: admin123
3. Reset password:
   python manage.py changepassword admin
```

### Problem: Database errors
```
Solution:
1. Reset database:
   rm db.sqlite3
   python manage.py migrate
   python create_sample_data.py
```

### Problem: Missing static files
```
Solution:
python manage.py collectstatic --noinput
```

---

## 📚 Documentation Files

For more detailed information, see:
- **FIXES_AND_GUIDE.md** - Complete user guide
- **ERROR_RESOLUTION_REPORT.md** - What was fixed
- **VERIFICATION_COMPLETE.md** - Test results
- **API_DOCUMENTATION.md** - Full API reference
- **DEPLOYMENT_CHECKLIST.md** - Production setup
- **README.md** - General information

---

## ✅ What You Can Do Right Now

1. ✓ View predictions on dashboard
2. ✓ Make new predictions
3. ✓ Explore historical data
4. ✓ Find hospitals
5. ✓ Access admin panel
6. ✓ Use REST APIs
7. ✓ Export data
8. ✓ View analytics
9. ✓ Train ML models
10. ✓ Manage everything

---

## 🎓 Learning Path

**Beginner** (10 minutes)
1. View home page
2. Make a prediction
3. Check dashboard

**Intermediate** (30 minutes)
1. Explore history page
2. Find hospitals on map
3. Login to admin panel
4. Browse admin interface

**Advanced** (1+ hour)
1. Use API endpoints
2. Train custom models
3. Import real data
4. Export results
5. Explore Django shell

---

## 💡 Tips & Tricks

- Use realistic coordinates (latitude -90 to 90, longitude -180 to 180)
- Magnitude typically ranges 1-9 for earthquakes
- Admin panel has search and filter on all pages
- Predictions show both computed magnitude and risk level
- Hospital map is interactive - drag to pan, scroll to zoom
- All API responses are JSON format
- Sample data can be deleted from admin panel

---

## 🎉 You're All Set!

**Your application is fully functional with:**
- ✓ 12 working views
- ✓ 7 database models
- ✓ 10 ML algorithms
- ✓ 3 REST API endpoints
- ✓ Professional admin interface
- ✓ Sample data loaded
- ✓ Admin user created

**Start using it now at: http://localhost:8000**

---

**Questions?** Check the documentation files or explore the admin panel!
