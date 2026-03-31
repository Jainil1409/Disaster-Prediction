import os
import django
import random
from datetime import datetime, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from apps.disaster.models import Prediction, DomainModel, DisasterDataset, TrainedModel
from apps.hospital.models import Hospital, HospitalCapacity

# Clear existing data
Prediction.objects.all().delete()
DomainModel.objects.all().delete()
DisasterDataset.objects.all().delete()
Hospital.objects.all().delete()

print("Creating sample disaster prediction data...")

# Create sample predictions
disaster_types = ['earthquake', 'flood', 'cyclone']
risk_levels = ['low', 'medium', 'high']

for i in range(15):
    Prediction.objects.create(
        disaster_type=random.choice(disaster_types),
        latitude=random.uniform(-60, 60),
        longitude=random.uniform(-180, 180),
        magnitude=random.uniform(1, 9),
        risk_level=random.choice(risk_levels),
        confidence=random.uniform(0.7, 0.99),
    )
print("✓ Created 15 sample predictions")

# Create sample historical disasters
for i in range(20):
    DomainModel.objects.create(
        disaster_type=random.choice(disaster_types),
        latitude=random.uniform(-60, 60),
        longitude=random.uniform(-180, 180),
        magnitude=random.uniform(1, 9),
        date=datetime.now().date() - timedelta(days=random.randint(1, 365)),
        location=random.choice(['San Francisco', 'Tokyo', 'Delhi', 'Bangkok', 'Istanbul', 'Mumbai']),
        country=random.choice(['USA', 'Japan', 'India', 'Thailand', 'Turkey']),
        depth=random.uniform(5, 600),
    )
print("✓ Created 20 sample historical disasters")

# Create sample hospitals
hospitals_data = [
    {'name': 'City General Hospital', 'latitude': 40.7128, 'longitude': -74.0060, 'city': 'New York', 'state': 'NY', 'beds': 500},
    {'name': 'County Medical Center', 'latitude': 34.0522, 'longitude': -118.2437, 'city': 'Los Angeles', 'state': 'CA', 'beds': 450},
    {'name': 'Regional Health Complex', 'latitude': 41.8781, 'longitude': -87.6298, 'city': 'Chicago', 'state': 'IL', 'beds': 400},
    {'name': 'Metropolitan Hospital', 'latitude': 28.7041, 'longitude': 77.1025, 'city': 'Delhi', 'state': 'DL', 'beds': 300},
    {'name': 'State Teaching Hospital', 'latitude': 19.0760, 'longitude': 72.8777, 'city': 'Mumbai', 'state': 'MH', 'beds': 350},
]

for hosp_data in hospitals_data:
    hospital = Hospital.objects.create(
        name=hosp_data['name'],
        latitude=hosp_data['latitude'],
        longitude=hosp_data['longitude'],
        address=f"{random.randint(100, 999)} Main Street, {hosp_data['city']}",
        city=hosp_data['city'],
        state=hosp_data['state'],
        phone=f"+1{random.randint(2000000000, 9999999999)}",
        beds=hosp_data['beds'],
    )
    
    # Create capacity records
    HospitalCapacity.objects.create(
        hospital=hospital,
        total_beds=hosp_data['beds'],
        available_beds=random.randint(hosp_data['beds']//4, hosp_data['beds']//2),
        occupied_beds=random.randint(hosp_data['beds']//4, hosp_data['beds']//2),
    )
print(f"✓ Created {len(hospitals_data)} sample hospitals with capacity data")

print("\n" + "="*60)
print("Sample Data Created Successfully!")
print("="*60)
print(f"\nYou can now access the application:")
print("  Admin Panel: http://localhost:8000/admin")
print("    Username: admin")
print("    Password: admin123")
print("\n  Main Application: http://localhost:8000")
print("  Dashboard: http://localhost:8000/disaster/dashboard/")
print("  Predictions: http://localhost:8000/disaster/prediction/")
print("  History: http://localhost:8000/disaster/history/")
print("  Hospitals: http://localhost:8000/hospital/list/")
