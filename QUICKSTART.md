# Quick Start Guide

## Disaster Prediction System - Get Started in 5 Minutes

### Prerequisites
- Python 3.9 or later
- pip package manager

### Step 1: Clone Repository
```bash
cd C:\Kavan
git clone <repo-url>
cd disaster_prediction_django
```

### Step 2: Run Setup Script (Windows)
```bash
setup.bat
```

**Or manually (All OS):**
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
```

### Step 3: Copy Data Files
Place these files in the `data/` directory:
- `earthquakeUSCS.csv`
- `flood_risk_dataset_india.csv`
- `pacific.csv`
- `hospitals (2).geojson`

### Step 4: Load Data
```bash
python manage.py load_data
```

### Step 5: Run Server
```bash
python manage.py runserver
```

### Step 6: Access Application
- **Frontend**: http://localhost:8000
- **Admin**: http://localhost:8000/admin
- **API**: http://localhost:8000/api/

---

## Key URLs

| Page | URL | Purpose |
|------|-----|---------|
| Home | `/` | Dashboard overview |
| Dashboard | `/disaster/dashboard/` | Analytics |
| Prediction | `/disaster/prediction/` | Make predictions |
| History | `/disaster/history/` | View past events |
| Hospitals | `/disaster/hospital/` | Hospital locator |
| Admin | `/admin/` | Django admin |

---

## First Time Tasks

1. **Create Superuser**: Already done in setup
2. **Load Data**: `python manage.py load_data`
3. **Train Models**: Go to Admin → Model Training
4. **Make Prediction**: Go to Predict page
5. **View Results**: Check Dashboard

---

## Common Commands

```bash
# Start development server
python manage.py runserver

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Load data
python manage.py load_data

# Access Django shell
python manage.py shell

# Run tests
python manage.py test

# Clear cache
python manage.py clear_cache
```

---

## Troubleshooting

### Issue: "No module named 'django'"
**Solution**: Activate venv and install requirements
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Issue: "Port 8000 already in use"
**Solution**: Use different port
```bash
python manage.py runserver 8001
```

### Issue: "Database locked"
**Solution**: Delete `db.sqlite3` and re-migrate
```bash
rm db.sqlite3
python manage.py migrate
```

### Issue: "Data not showing"
**Solution**: Run load_data command
```bash
python manage.py load_data
```

---

## Next Steps

1. Explore the admin interface
2. Make your first prediction
3. Review historical data
4. Check hospital locations
5. Train custom models

For detailed documentation, see `README.md`
