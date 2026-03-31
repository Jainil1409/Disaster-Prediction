from django.core.management.base import BaseCommand
from django.conf import settings
import json
import pandas as pd
import os
from apps.hospital.models import Hospital
from apps.disaster.models import DomainModel
import logging

logger = logging.getLogger(__name__)


class Command(BaseCommand):
    help = 'Load hospitals from GeoJSON and disaster data from CSV files'

    def handle(self, *args, **options):
        self.stdout.write('Loading data...')
        
        # Load hospitals
        try:
            geojson_file = os.path.join(settings.DATA_DIR, 'hospitals (2).geojson')
            if os.path.exists(geojson_file):
                self.load_hospitals(geojson_file)
                self.stdout.write(self.style.SUCCESS('✓ Hospitals loaded'))
            else:
                self.stdout.write(self.style.WARNING(f'GeoJSON file not found: {geojson_file}'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Error loading hospitals: {e}'))
        
        # Load earthquake data
        try:
            eq_file = os.path.join(settings.DATA_DIR, 'earthquakeUSCS.csv')
            if os.path.exists(eq_file):
                self.load_earthquakes(eq_file)
                self.stdout.write(self.style.SUCCESS('✓ Earthquake data loaded'))
            else:
                self.stdout.write(self.style.WARNING(f'CSV file not found: {eq_file}'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Error loading earthquakes: {e}'))
        
        self.stdout.write(self.style.SUCCESS('Data loading completed'))

    def load_hospitals(self, geojson_file):
        """Load hospitals from GeoJSON file"""
        with open(geojson_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        count = 0
        for feature in data.get('features', []):
            if feature.get('geometry', {}).get('type') == 'Point':
                lon, lat = feature['geometry']['coordinates']
                props = feature.get('properties', {})
                
                hospital, created = Hospital.objects.get_or_create(
                    latitude=lat,
                    longitude=lon,
                    defaults={
                        'name': props.get('NAME', 'Hospital'),
                        'address': props.get('ADDRESS', ''),
                        'city': props.get('CITY', ''),
                        'state': props.get('STATE', ''),
                        'zip_code': props.get('ZIP', ''),
                        'phone': props.get('TELEPHONE', ''),
                        'beds': props.get('BEDS'),
                        'helipad': props.get('HELIPAD', False),
                        'facilities': props.get('FACILITIES', []),
                    }
                )
                if created:
                    count += 1
        
        self.stdout.write(f'Created {count} hospitals')

    def load_earthquakes(self, csv_file):
        """Load earthquake data from CSV file"""
        df = pd.read_csv(csv_file)
        
        # Rename columns if needed
        column_map = {
            'Latitude (N)': 'latitude',
            'Longitude (E)': 'longitude',
            'Magnitude': 'magnitude',
            'Location': 'location',
            'Country': 'country',
        }
        
        for old, new in column_map.items():
            if old in df.columns:
                df = df.rename(columns={old: new})
        
        count = 0
        for _, row in df.iterrows():
            try:
                DomainModel.objects.get_or_create(
                    latitude=float(row.get('latitude')),
                    longitude=float(row.get('longitude')),
                    magnitude=float(row.get('magnitude')),
                    defaults={
                        'disaster_type': 'earthquake',
                        'location': str(row.get('location', '')),
                        'country': str(row.get('country', '')),
                    }
                )
                count += 1
            except (ValueError, KeyError) as e:
                logger.warning(f"Skipping row: {e}")
        
        self.stdout.write(f'Created {count} earthquake records')
