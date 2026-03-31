from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, FileResponse
from django.views.decorators.http import require_POST, require_GET
from django.contrib import messages
from django.conf import settings
from django.db.models import Q, Count
import json
import random
import os
import logging
import folium
from geopy.distance import geodesic

from apps.disaster.models import Prediction, TrainedModel, DomainModel, Report
from apps.disaster.forms import PredictionForm, MapFilterForm
from apps.disaster.utils import DisasterPredictor
from apps.hospital.models import Hospital

logger = logging.getLogger(__name__)


def index(request):
    """Home page with overview"""
    total_predictions = Prediction.objects.count()
    active_model = TrainedModel.objects.filter(is_active=True).first()
    recent_predictions = Prediction.objects.all()[:5]
    
    context = {
        'total_predictions': total_predictions,
        'active_model': active_model,
        'recent_predictions': recent_predictions,
    }
    return render(request, 'disaster/index.html', context)


def dashboard(request):
    """Main dashboard with analytics"""
    import plotly.graph_objects as go
    import pandas as pd
    
    # Get statistics
    predictions = Prediction.objects.all()

    stats = {
        'total_predictions': predictions.count(),
        'high_risk': predictions.filter(risk_level='high').count(),
        'medium_risk': predictions.filter(risk_level='medium').count(),
        'low_risk': predictions.filter(risk_level='low').count(),
        'by_type': json.dumps(dict(predictions.values('disaster_type').annotate(count=Count('id')).values_list('disaster_type', 'count'))),
    }

    # Get recent data
    recent_predictions = predictions.order_by('-created_at')[:10]

    # Generate 3D Earth map
    earth_map_html = ""
    try:
        data_path = os.path.join(settings.DATA_DIR, 'earthquakeUSCS.csv')
        if os.path.exists(data_path):
            data = pd.read_csv(data_path).head(1000)

            earth_fig = go.Figure()
            earth_fig.add_trace(go.Scattergeo(
                lon=data["longitude"],
                lat=data["latitude"],
                text=data["mag"],
                mode='markers',
                marker=dict(
                    size=data["mag"] * 2,
                    color=data["mag"],
                )
            ))
            
            earth_fig.update_layout(
                title='Global Earthquake Visualization',
                geo=dict(
                    projection_type="orthographic",
                    showland=True,
                    landcolor="rgb(243, 243, 243)",
                    countrycolor="rgb(204, 204, 204)"
                ),
                height=600,
                margin={"r":0,"t":40,"l":0,"b":0}
            )
            earth_map_html = earth_fig.to_html(full_html=False, include_plotlyjs='cdn')
    except Exception as e:
        logger.error(f"Error generating 3D map: {e}")

    context = {
        'stats': stats,
        'recent_predictions': recent_predictions,
        'earth_map_html': earth_map_html,
    }
    return render(request, 'disaster/dashboard.html', context)


def prediction_view(request):
    """Make predictions"""
    form = PredictionForm()
    models = TrainedModel.objects.filter(is_active=True)
    
    if request.method == 'POST':
        form = PredictionForm(request.POST)
        if form.is_valid():
            prediction = form.save(commit=False)
            prediction.user = request.user if request.user.is_authenticated else None
            
            # Calculate risk_level and make AI prediction overrides if model exists
            predictor = DisasterPredictor()
            calculated_risk = predictor.get_risk_level(prediction.magnitude, prediction.disaster_type)
            prediction.risk_level = calculated_risk.lower()
            prediction.confidence = 85.0  # Base confidence or you can get from ML model

            # Get active model
            active_model = TrainedModel.objects.filter(is_active=True).first()  
            if active_model:
                prediction.model_used = active_model
                # Optional: If you want to actually predict magnitude based on purely lat/long:
                # Type, mag, risk = predictor.predict_disaster(prediction.latitude, prediction.longitude)
                # if Type and mag:
                #     prediction.magnitude = mag
                #     prediction.disaster_type = Type
                #     prediction.risk_level = risk.lower()

            prediction.save()
            messages.success(request, 'Prediction successfully generated!')       
            return redirect('disaster:prediction_detail', pk=prediction.pk)     
        else:
            messages.error(request, 'Please correct the errors below.')

    context = {
        'form': form,
        'models': models,
    }
    return render(request, 'disaster/prediction.html', context)


def prediction_detail(request, pk):
    """View prediction details and render interactive map"""
    prediction = get_object_or_404(Prediction, pk=pk)

    # Initialize generic folium map
    m = folium.Map(location=[prediction.latitude, prediction.longitude], zoom_start=9, tiles="OpenStreetMap")
    
    # Impact radius roughly based on magnitude (e.g., 20km per magnitude point)
    radius_km = prediction.magnitude * 20 if prediction.magnitude else 50
    
    # Draw impact circle
    folium.Circle(
        location=[prediction.latitude, prediction.longitude],
        radius=radius_km * 1000, # in meters
        color="red" if prediction.risk_level == 'high' else ("orange" if prediction.risk_level == 'medium' else "yellow"),
        fill=True,
        fill_opacity=0.3,
        popup=f"Impact Radius: {radius_km} km"
    ).add_to(m)
    
    # Draw prediction marker
    folium.Marker(
        [prediction.latitude, prediction.longitude],
        popup=f"<b>{prediction.disaster_type.title()} Risk</b><br>Magnitude: {prediction.magnitude}<br>Risk: {prediction.risk_level}",
        icon=folium.Icon(color="red", icon="warning-sign")
    ).add_to(m)

    # -------------------------
    # BUILDING DAMAGE ANALYSIS
    # -------------------------
    buildings = []
    # Create 30 simulated buildings around the epicenter
    magnitude_factor = prediction.magnitude if prediction.magnitude else 5.0
    
    for i in range(30):
        b_lat = prediction.latitude + random.uniform(-0.1, 0.1) * (magnitude_factor / 5.0)
        b_lon = prediction.longitude + random.uniform(-0.1, 0.1) * (magnitude_factor / 5.0)
        b_dist = geodesic((prediction.latitude, prediction.longitude), (b_lat, b_lon)).kilometers
        
        if b_dist < radius_km * 0.3:
            damage = "Severe"
            color = "red"
        elif b_dist < radius_km * 0.7:
            damage = "Moderate"
            color = "orange"
        else:
            damage = "Minor"
            color = "green"
            
        buildings.append({"lat": b_lat, "lon": b_lon, "damage": damage, "color": color})
        
        # Add building to map
        folium.CircleMarker(
            location=[b_lat, b_lon],
            radius=5,
            color=color,
            fill=True,
            fill_opacity=0.7,
            popup=f"Building Damage: {damage}"
        ).add_to(m)

    # Add Nearby Hospitals
    hospitals = Hospital.objects.all()
    nearby_hospitals = []

    for hospital in hospitals:
        dist = geodesic((prediction.latitude, prediction.longitude), (hospital.latitude, hospital.longitude)).kilometers
        if dist <= radius_km * 3.0:  # within 3x of impact radius
            nearby_hospitals.append((hospital, dist))
            folium.Marker(
                [hospital.latitude, hospital.longitude],
                popup=f"<b>HOSPITAL: {hospital.name}</b><br>{hospital.beds} Beds<br>Distance: {dist:.1f} km",
                icon=folium.Icon(color="blue", icon="plus")
            ).add_to(m)

    # Draw polyline route to closest hospital
    if nearby_hospitals:
        nearby_hospitals.sort(key=lambda x: x[1])
        closest = nearby_hospitals[0][0]
        # Shortest Route
        folium.PolyLine(
            locations=[[prediction.latitude, prediction.longitude], [closest.latitude, closest.longitude]],
            color="green",
            weight=5,
            tooltip="Shortest Route to Hospital"
        ).add_to(m)
        
        # Safe Route (curved)
        mid_lat = (prediction.latitude + closest.latitude) / 2 + 0.1
        mid_lon = (prediction.longitude + closest.longitude) / 2 + 0.1
        safe_route = [(prediction.latitude, prediction.longitude), (mid_lat, mid_lon), (closest.latitude, closest.longitude)]
        folium.PolyLine(
            locations=safe_route,
            color="blue",
            weight=5,
            tooltip="Safe Path",
            dash_array="10, 10"
        ).add_to(m)
        
        # Fit bounds to show both prediction & hospital
        m.fit_bounds([
            [prediction.latitude, prediction.longitude],
            [closest.latitude, closest.longitude]
        ])

    map_html = m._repr_html_()

    # -------------------------
    # SENSOR DATA SIMULATION
    # -------------------------
    vibration = round(random.uniform(magnitude_factor * 0.8, magnitude_factor * 1.2), 2)
    gps = round(random.uniform(0.5, 5.0) * magnitude_factor, 2)
    radon = round(random.uniform(50, 300) * magnitude_factor / 5, 2)
    
    # Count damages
    severe_count = sum(1 for b in buildings if b['damage'] == 'Severe')
    moderate_count = sum(1 for b in buildings if b['damage'] == 'Moderate')
    minor_count = sum(1 for b in buildings if b['damage'] == 'Minor')

    context = {
        'prediction': prediction,
        'map_html': map_html,
        'radius_km': radius_km,
        'closest_hospitals': [h[0] for h in nearby_hospitals[:5]],
        'sensor_vibration': vibration,
        'sensor_gps': gps,
        'sensor_radon': radon,
        'severe_count': severe_count,
        'moderate_count': moderate_count,
        'minor_count': minor_count,
    }
    return render(request, 'disaster/prediction_detail.html', context)


def hospital_system(request):
    """Hospital system and disaster response"""
    hospitals = Hospital.objects.all()
    
    # Get hospital GeoJSON data
    geojson_data = {
        'type': 'FeatureCollection',
        'features': []
    }
    
    for hospital in hospitals:
        feature = {
            'type': 'Feature',
            'geometry': {
                'type': 'Point',
                'coordinates': [hospital.longitude, hospital.latitude]
            },
            'properties': {
                'id': hospital.id,
                'name': hospital.name,
                'address': hospital.address,
                'city': hospital.city,
                'phone': hospital.phone,
                'beds': hospital.beds or 0,
            }
        }
        geojson_data['features'].append(feature)
    
    context = {
        'hospitals': hospitals,
        'geojson_data': json.dumps(geojson_data),
    }
    return render(request, 'disaster/hospital_system.html', context)


def api_predict(request):
    """API endpoint for predictions"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            
            # Initialize predictor
            predictor = DisasterPredictor()
            data_dir = settings.DATA_DIR
            
            latitude = float(data.get('latitude'))
            longitude = float(data.get('longitude'))
            
            disaster_type, magnitude, risk_level = predictor.predict_disaster(latitude, longitude)
            
            return JsonResponse({
                'success': True,
                'disaster_type': disaster_type,
                'magnitude': round(magnitude, 2) if magnitude else None,
                'risk_level': risk_level,
            })
        except Exception as e:
            logger.error(f"Prediction error: {e}")
            return JsonResponse({'success': False, 'error': str(e)}, status=400)
    
    return JsonResponse({'success': False, 'error': 'Invalid request'}, status=400)


def api_get_data(request):
    """API endpoint to get GeoJSON data"""
    filter_type = request.GET.get('type', 'earthquakes')
    
    if filter_type == 'earthquakes':
        data = DomainModel.objects.filter(disaster_type='earthquake')
    elif filter_type == 'floods':
        data = DomainModel.objects.filter(disaster_type='flood')
    elif filter_type == 'cyclones':
        data = DomainModel.objects.filter(disaster_type='cyclone')
    else:
        data = DomainModel.objects.all()
    
    geojson_data = {
        'type': 'FeatureCollection',
        'features': []
    }
    
    for item in data[:100]:  # Limit to 100 items
        feature = {
            'type': 'Feature',
            'geometry': {
                'type': 'Point',
                'coordinates': [item.longitude, item.latitude]
            },
            'properties': {
                'magnitude': item.magnitude,
                'location': item.location or 'Unknown',
                'disaster_type': item.disaster_type,
            }
        }
        geojson_data['features'].append(feature)
    
    return JsonResponse(geojson_data)


@login_required
def model_training(request):
    """Train ML models"""
    if request.method == 'POST':
        try:
            # Initialize predictor
            predictor = DisasterPredictor()
            predictor.quick_mode = request.POST.get('quick_mode') == 'on'
            
            # Load data
            data_dir = settings.DATA_DIR
            df = predictor.load_and_preprocess_data(data_dir)
            
            # Train models
            predictor.train_regression_models(df)
            predictor.train_classification_models(df)
            
            # Save models
            model_path = os.path.join(settings.ML_MODELS_DIR, 'disaster_model.pkl')
            predictor.save_models(model_path)
            
            messages.success(request, 'Models trained successfully!')
            return redirect('disaster:dashboard')
            
        except Exception as e:
            logger.error(f"Training error: {e}")
            messages.error(request, f'Error training models: {str(e)}')
    
    return render(request, 'disaster/model_training.html')



def earthquake_history(request):
    """View past earthquake and disaster predictions"""
    history = Prediction.objects.all().order_by('-created_at')
    
    # Filter form
    form = MapFilterForm(request.GET)
    
    if form.is_valid():
        disaster_type = form.cleaned_data.get('disaster_type')
        min_magnitude = form.cleaned_data.get('min_magnitude')
        max_magnitude = form.cleaned_data.get('max_magnitude')
        
        if disaster_type:
            history = history.filter(disaster_type=disaster_type)
        if min_magnitude is not None:
            history = history.filter(magnitude__gte=min_magnitude)
        if max_magnitude is not None:
            history = history.filter(magnitude__lte=max_magnitude)
            
    # Limit to latest 100 for performance on map
    history_list = history[:100]
    
    # Initialize map covering a wide area
    m = folium.Map(location=[20.0, 0.0], zoom_start=2, tiles="OpenStreetMap")
    
    for item in history_list:
        if item.latitude and item.longitude:
            color = "red" if item.risk_level == 'high' else ("orange" if item.risk_level == 'medium' else "green")
            popup_html = f"<b>{item.disaster_type.title()}</b><br>Magnitude: {item.magnitude}<br>Risk: {item.risk_level}<br>Date: {item.created_at.strftime('%Y-%m-%d')}"
            folium.CircleMarker(
                location=[item.latitude, item.longitude],
                radius=item.magnitude * 1.5 if item.magnitude else 5,
                color=color,
                fill=True,
                fill_opacity=0.6,
                popup=popup_html
            ).add_to(m)
            
    map_html = m._repr_html_()

    context = {
        'history': history,
        'form': form,
        'map_html': map_html
    }
    return render(request, 'disaster/history.html', context)
