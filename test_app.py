#!/usr/bin/env python
"""
Test script to verify all app functionalities are working
"""
import os
import sys
import django
from pathlib import Path

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
sys.path.insert(0, str(Path(__file__).resolve().parent))
django.setup()

from django.apps import apps
from django.db import connection
from apps.disaster.models import Prediction, TrainedModel, DomainModel, DisasterDataset, Report
from apps.hospital.models import Hospital, HospitalCapacity
from apps.disaster.utils import DisasterPredictor
from apps.disaster.forms import PredictionForm, MapFilterForm

def test_database_connection():
    """Test database connection"""
    print("Testing database connection...")
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            print("✓ Database connection successful")
        return True
    except Exception as e:
        print(f"✗ Database connection failed: {e}")
        return False

def test_models():
    """Test if all models are properly defined"""
    print("\nTesting models...")
    models_to_test = [
        ('Prediction', Prediction),
        ('TrainedModel', TrainedModel),
        ('DomainModel', DomainModel),
        ('DisasterDataset', DisasterDataset),
        ('Report', Report),
        ('Hospital', Hospital),
        ('HospitalCapacity', HospitalCapacity),
    ]
    
    for name, model in models_to_test:
        try:
            count = model.objects.count()
            print(f"✓ {name} model working ({count} records)")
        except Exception as e:
            print(f"✗ {name} model failed: {e}")
            return False
    return True

def test_utils():
    """Test utility functions"""
    print("\nTesting utility functions...")
    try:
        predictor = DisasterPredictor()
        print("✓ DisasterPredictor instantiated")
        
        # Test risk level calculation
        risk = predictor.get_risk_level(7.5, 'earthquake')
        print(f"✓ Risk level calculation working: magnitude 7.5 = {risk} risk")
        
        return True
    except Exception as e:
        print(f"✗ Utility functions failed: {e}")
        return False

def test_forms():
    """Test forms"""
    print("\nTesting forms...")
    try:
        form1 = PredictionForm()
        print("✓ PredictionForm instantiated")
        
        form2 = MapFilterForm()
        print("✓ MapFilterForm instantiated")
        
        return True
    except Exception as e:
        print(f"✗ Forms failed: {e}")
        return False

def test_views_import():
    """Test if views can be imported"""
    print("\nTesting views imports...")
    try:
        from apps.disaster import views as disaster_views
        from apps.hospital import views as hospital_views
        
        required_functions = [
            'index', 'dashboard', 'prediction_view', 'prediction_detail',
            'earthquake_history', 'hospital_system', 'api_predict', 'api_get_data',
            'model_training'
        ]
        
        for func_name in required_functions:
            if hasattr(disaster_views, func_name):
                print(f"✓ {func_name} view exists")
            else:
                print(f"✗ {func_name} view missing")
                return False
        
        hospital_funcs = ['hospital_list', 'hospital_detail', 'api_nearby_hospitals']
        for func_name in hospital_funcs:
            if hasattr(hospital_views, func_name):
                print(f"✓ {func_name} view exists")
            else:
                print(f"✗ {func_name} view missing")
                return False
        
        return True
    except Exception as e:
        print(f"✗ Views import failed: {e}")
        return False

def test_templates():
    """Test if template files exist"""
    print("\nTesting template files...")
    base_path = Path(__file__).parent
    templates_to_check = [
        ('disaster/base.html', base_path / 'apps' / 'disaster' / 'templates' / 'disaster' / 'base.html'),
        ('disaster/index.html', base_path / 'apps' / 'disaster' / 'templates' / 'disaster' / 'index.html'),
        ('disaster/dashboard.html', base_path / 'apps' / 'disaster' / 'templates' / 'disaster' / 'dashboard.html'),
        ('disaster/prediction.html', base_path / 'apps' / 'disaster' / 'templates' / 'disaster' / 'prediction.html'),
        ('hospital/hospital_list.html', base_path / 'apps' / 'hospital' / 'templates' / 'hospital' / 'hospital_list.html'),
    ]
    
    all_exist = True
    for name, path in templates_to_check:
        if path.exists():
            print(f"✓ {name}")
        else:
            print(f"✗ {name} - File not found at {path}")
            all_exist = False
    
    return all_exist

def main():
    """Run all tests"""
    print("=" * 60)
    print("DISASTER PREDICTION SYSTEM - FUNCTIONALITY TEST")
    print("=" * 60)
    
    tests = [
        ("Database Connection", test_database_connection),
        ("Models", test_models),
        ("Utility Functions", test_utils),
        ("Forms", test_forms),
        ("Views Import", test_views_import),
        ("Templates", test_templates),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"\n✗ {test_name} test crashed: {e}")
            results.append((test_name, False))
    
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✓ PASSED" if result else "✗ FAILED"
        print(f"{test_name}: {status}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n✓ ALL TESTS PASSED - APPLICATION IS READY!")
        return 0
    else:
        print(f"\n✗ {total - passed} TEST(S) FAILED - PLEASE FIX ISSUES ABOVE")
        return 1

if __name__ == '__main__':
    sys.exit(main())
