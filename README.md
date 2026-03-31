# Disaster Prediction System - Django Web Application

Advanced Machine Learning-based Natural Disaster Prediction & Hospital Emergency Response System

## Project Overview

This is a comprehensive Django-based web application for predicting and managing natural disasters including earthquakes, floods, and cyclones. The system uses advanced machine learning algorithms to assess disaster risks and helps coordinate hospital emergency response.

## Features

- **Disaster Prediction** - ML-based predictions for earthquakes, floods, and cyclones
- **Risk Assessment** - Automatic risk level calculation (Low, Medium, High)
- **Hospital Management** - Locate nearby hospitals during emergencies
- **Disaster History** - View historical earthquake and disaster records
- **Analytics Dashboard** - Comprehensive statistics and visualizations
- **Model Training** - Train and optimize ML models with custom parameters
- **API Endpoints** - RESTful APIs for predictions and data retrieval
- **Admin Panel** - Django admin interface for data management

## Project Structure

```
disaster_prediction_django/
├── apps/
│   ├── disaster/                 # Main disaster prediction app
│   │   ├── migrations/
│   │   ├── templates/
│   │   │   ├── disaster/
│   │   │   │   ├── base.html
│   │   │   │   ├── index.html
│   │   │   │   ├── dashboard.html
│   │   │   │   ├── prediction.html
│   │   │   │   ├── prediction_detail.html
│   │   │   │   ├── hospital_system.html
│   │   │   │   └── earthquake_history.html
│   │   │   └── includes/
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── forms.py
│   │   ├── models.py
│   │   ├── urls.py
│   │   ├── views.py
│   │   └── utils.py              # DisasterPredictor class
│   │
│   └── hospital/                 # Hospital management app
│       ├── migrations/
│       ├── templates/
│       │   └── hospital/
│       │       ├── hospital_list.html
│       │       └── hospital_detail.html
│       ├── admin.py
│       ├── apps.py
│       ├── models.py
│       ├── urls.py
│       └── views.py
│
├── config/                       # Django project configuration
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── static/                       # Static files
│   ├── css/
│   ├── js/
│   └── img/
│
├── media/                        # User uploads
│   ├── models/
│   └── reports/
│
├── data/                         # Data files
│   ├── earthquakeUSCS.csv
│   ├── flood_risk_dataset_india.csv
│   ├── pacific.csv
│   └── hospitals (2).geojson
│
├── manage.py
├── requirements.txt
└── README.md
```

## Installation & Setup

### Prerequisites
- Python 3.9+
- pip (Python package manager)
- Virtual environment (optional but recommended)

### Step 1: Clone and Setup

```bash
# Clone the repository
git clone <repository-url>
cd disaster_prediction_django

# Create virtual environment (optional)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Database Setup

```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser for admin
python manage.py createsuperuser
```

### Step 3: Load Static Files

```bash
python manage.py collectstatic --noinput
```

### Step 4: Copy Data Files

Copy your CSV data files and GeoJSON files to the `data/` directory:
- `earthquakeUSCS.csv`
- `flood_risk_dataset_india.csv`
- `pacific.csv`
- `hospitals (2).geojson`

### Step 5: Run Development Server

```bash
python manage.py runserver
```

Visit `http://localhost:8000` in your browser.

## Usage

### Making Predictions

1. Navigate to **Predict** section
2. Select disaster type (Earthquake, Flood, or Cyclone)
3. Enter location coordinates (Latitude, Longitude)
4. Provide magnitude estimate
5. Submit to get risk prediction

### Viewing Analytics

- **Dashboard**: Summary statistics and recent predictions
- **History**: Browse historical disaster records with filters
- **Hospital System**: Locate nearby hospitals for emergency response

### Training Models

1. Go to **Admin Panel** → **Model Training**
2. Select ML algorithm and parameters
3. Toggle Quick Mode for faster training
4. Train models on historical data
5. Activate best performing model

### API Endpoints

```
POST   /disaster/api/predict/       - Make prediction
GET    /disaster/api/data/          - Get GeoJSON data
GET    /hospital/api/nearby/        - Find nearby hospitals
```

## Machine Learning Models

### Classification Models (Disaster Type)
- Random Forest Classifier
- Support Vector Machine (SVM)
- Logistic Regression
- Gradient Boosting
- K-Nearest Neighbors

### Regression Models (Magnitude)
- Random Forest Regressor
- Support Vector Regression (SVR)
- Ridge Regression
- Lasso Regression
- XGBoost Regressor

## Database Models

### Disaster App Models
- **DisasterDataset** - Raw disaster datasets
- **TrainedModel** - Saved ML models
- **Prediction** - User predictions with results
- **DomainModel** - Historical disaster records
- **Report** - Generated PDF reports

### Hospital App Models
- **Hospital** - Hospital information and location
- **HospitalCapacity** - Real-time bed availability

## Configuration

Edit `config/settings.py` for:
- Database settings (default: SQLite)
- Static/Media file paths
- Machine learning model directory
- API settings
- CORS allowed origins

## Deployment

### Using Gunicorn

```bash
pip install gunicorn
gunicorn config.wsgi:application --bind 0.0.0.0:8000
```

### Using Docker

Create `Dockerfile`:
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000"]
```

Build and run:
```bash
docker build -t disaster-pred .
docker run -p 8000:8000 disaster-pred
```

## Environment Variables

Create a `.env` file:
```
DEBUG=False
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_URL=postgresql://user:password@localhost/dbname
ML_MODELS_DIR=/path/to/models
DATA_DIR=/path/to/data
```

## Testing

```bash
python manage.py test
```

## Admin Interface

Access admin at: `http://localhost:8000/admin`

Manage:
- Disaster datasets
- Trained models
- Predictions
- Hospital information
- Reports

## Performance Optimization

- Enable caching: `pip install django-caching-decorator`
- Use Redis for sessions: Configure in settings
- Enable async tasks: Setup Celery
- Database indexing: Already configured in models

## Troubleshooting

### Models not loading
- Check `ML_MODELS_DIR` path in settings
- Ensure model files are readable

### Data not showing
- Verify CSV files in `data/` directory
- Check column names match model expectations
- Review Django logs for import errors

### Slow predictions
- Enable Quick Mode for faster training
- Reduce dataset size
- Use simpler models (Random Forest vs. XGBoost)

## Contributing

1. Create feature branch: `git checkout -b feature/name`
2. Make changes and commit: `git commit -am 'Add feature'`
3. Push to branch: `git push origin feature/name`
4. Create Pull Request

## License

This project is licensed under the MIT License - see LICENSE file for details.

## Support

For issues, questions, or suggestions:
- Create GitHub Issue
- Email: support@example.com
- Documentation: See `/docs` folder

## Additional Notes

- System uses SQLite by default (suitable for development)
- For production, use PostgreSQL or MySQL
- Ensure CSV files have correct column names
- Hospital data should be in GeoJSON format
- Models are automatically validated before activation

## Changelog

### Version 1.0.0 (Initial Release)
- Disaster prediction using ML
- Hospital management system
- Analytics dashboard
- REST API endpoints
- Admin interface

---

**Last Updated**: March 30, 2024
**Version**: 1.0.0
