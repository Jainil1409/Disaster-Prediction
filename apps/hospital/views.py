from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_GET
from geopy.distance import geodesic
import json
import folium

from apps.hospital.models import Hospital


def hospital_list(request):
    """List all hospitals and display interactive map"""
    hospitals = Hospital.objects.all()

    # Create a folium map centered on a default location (or average of hospitals)
    if hospitals.exists():
        avg_lat = sum(h.latitude for h in hospitals) / hospitals.count()
        avg_lon = sum(h.longitude for h in hospitals) / hospitals.count()
        m = folium.Map(location=[avg_lat, avg_lon], zoom_start=6, tiles="OpenStreetMap")
    else:
        m = folium.Map(location=[21.17, 72.83], zoom_start=6, tiles="OpenStreetMap")

    # Add hospital markers
    for hospital in hospitals:
        popup_html = f"<b>{hospital.name}</b><br><small>{hospital.city}</small><br>Beds: {hospital.beds}"
        folium.Marker(
            [hospital.latitude, hospital.longitude],
            popup=folium.Popup(popup_html, max_width=300),
            icon=folium.Icon(color="blue", icon="info-sign"),
            tooltip=hospital.name
        ).add_to(m)

    map_html = m._repr_html_()

    context = {
        'hospitals': hospitals,
        'map_html': map_html,
    }
    return render(request, 'hospital/hospital_list.html', context)


def hospital_detail(request, pk):
    """Hospital detail page with specific map"""
    hospital = get_object_or_404(Hospital, pk=pk)

    m = folium.Map(location=[hospital.latitude, hospital.longitude], zoom_start=13, tiles="OpenStreetMap")
    folium.Marker(
        [hospital.latitude, hospital.longitude],
        popup=hospital.name,
        icon=folium.Icon(color="red", icon="plus"),
    ).add_to(m)
    
    map_html = m._repr_html_()

    context = {
        'hospital': hospital,
        'map_html': map_html,
    }
    return render(request, 'hospital/hospital_detail.html', context)


@require_GET
def api_nearby_hospitals(request):
    """API endpoint to find nearby hospitals"""
    try:
        latitude = float(request.GET.get('latitude'))
        longitude = float(request.GET.get('longitude'))
        radius_km = float(request.GET.get('radius', 50))
        
        hospitals = Hospital.objects.all()
        nearby = []
        
        for hospital in hospitals:
            distance = geodesic(
                (latitude, longitude),
                (hospital.latitude, hospital.longitude)
            ).kilometers
            
            if distance <= radius_km:
                nearby.append({
                    'id': hospital.id,
                    'name': hospital.name,
                    'latitude': hospital.latitude,
                    'longitude': hospital.longitude,
                    'distance': round(distance, 2),
                    'address': hospital.address,
                    'phone': hospital.phone,
                    'beds': hospital.beds or 0,
                })
        
        # Sort by distance
        nearby.sort(key=lambda x: x['distance'])
        
        return JsonResponse({'success': True, 'hospitals': nearby})
    
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=400)
